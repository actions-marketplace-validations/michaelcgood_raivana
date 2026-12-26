"""Server capability manifests: what each tool of a known MCP server can do, in the guard's vocabulary.

A manifest is data, not policy. It says, per tool, which legs of the lethal trifecta the tool supplies:

* **P** - reads private data (`reads_private`)
* **U** - ingests content an outsider can write (`ingests_untrusted`)
* **E** - sends data out or changes state (`egress`; derived from the action when not given)

Everything enforceable is generated from it by the compiler: the AuthZEN catalog (`to_catalog`), the Claude Code
`PreToolUse` hook table (`raivana.hooks`), and the Cedar and Rego policies (`raivana.guard`). Nobody hand-writes
Rego for a server: they describe the server once, here.

Manifests live in `raivana/data/manifests/*.yaml`. A new one is a 5-minute pull request: see CONTRIBUTING.md.
"""

from __future__ import annotations

import re
from functools import lru_cache
from importlib import resources
from pathlib import Path
from typing import Any, Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, field_validator

from ._hook_runtime import pick_manifests, read_only_on, signed_out, tool_prefix, words

SCHEMA = "raivana.capability-manifest/v1"
EGRESS_ACTIONS = {"share", "send", "write", "create", "update", "delete", "execute", "upload", "post"}
LEGS = ("P", "U", "E")


class ToolCapability(BaseModel):
    """One tool, in the same fields as the AuthZEN catalog's tool profile (plus `egress` and `note`)."""

    model_config = ConfigDict(extra="forbid")

    action: str
    resource_type: str
    url_arg: str | None = None
    destination: Literal["internal", "external"] | None = None
    reads_private: bool = False
    ingests_untrusted: bool = False
    egress: bool | None = None  # None: derived from the action / destination
    note: str | None = None

    @property
    def is_egress(self) -> bool:
        if self.egress is not None:
            return self.egress
        return self.action in EGRESS_ACTIONS or self.destination == "external"

    @property
    def legs(self) -> set[str]:
        return {leg for leg, on in (("P", self.reads_private), ("U", self.ingests_untrusted),
                                    ("E", self.is_egress)) if on}

    @property
    def is_write(self) -> bool:
        """A mutating tool: what a server's read-only switch turns off (URL egress such as a GET is not)."""
        return self.action in EGRESS_ACTIONS

    def legs_for(self, read_only: bool) -> set[str]:
        """Legs with the server's read-only switch on or off. Read-only removes a write tool's egress, but a tool
        that stays and only reads (Supabase execute_sql in a read-only transaction) still reads what it read."""
        return self.legs - {"E"} if read_only and self.is_write else self.legs

    def read_only_variant(self) -> ToolCapability:
        return self.model_copy(update={"action": "read", "egress": False}) if self.is_write else self

    def guard_profile(self) -> dict[str, Any]:
        """The tool in the bundled trifecta policy's vocabulary (data/guard/trifecta_policy.txt): egress is
        `share` of a `message` (to the URL's destination, else external), a private read is `read` of a
        `customer_record`, untrusted input is `fetch` of a `web_page`. The session flags carry the legs."""
        out: dict[str, Any] = {"reads_private": self.reads_private, "ingests_untrusted": self.ingests_untrusted}
        if self.is_egress:
            out.update(action="share", resource_type="message")
            if self.url_arg:
                out["url_arg"] = self.url_arg
            else:
                out["destination"] = self.destination or "external"
        elif self.reads_private:
            out.update(action="read", resource_type="customer_record")
        elif self.ingests_untrusted:
            out.update(action="fetch", resource_type="web_page")
        else:
            out.update(action="read", resource_type="customer_record")
        return out

    def profile(self) -> dict[str, Any]:
        """The AuthZEN catalog / guard ToolProfile fields."""
        return self.model_dump(include={"action", "resource_type", "url_arg", "destination", "reads_private",
                                        "ingests_untrusted"}, exclude_none=True)


class SignedOut(BaseModel):
    """How a browser server is started so that it holds no login: then what its pages show is not private data.
    Matched by `_hook_runtime.signed_out`; anything not listed here counts as signed in."""

    model_config = ConfigDict(extra="forbid")

    package: str  # regex: the npx package, with the versions that support these options
    env: str  # prefix of the environment variables the server reads
    requires: list[str]  # regexes over one option or NAME=value; each must be set
    harmless: list[str]  # regexes: options that cannot bring in a login, a profile, a config file or local files
    public: list[str]  # resource types whose content is then not private
    hint: str  # added to a refusal, for the user


class LocalEdits(BaseModel):
    """Tools that only change files on this machine. The runtime guard looks at the paths of each call and does not
    count it as egress when they are ordinary local files (`_hook_runtime.stays_local`). Everything that does not see
    the arguments (the scan, the policies, the AuthZEN catalog) still counts these tools as egress."""

    model_config = ConfigDict(extra="forbid")

    package: str  # regex: the npx or uvx package, with the versions this holds for
    tools: dict[str, list[str]]  # tool -> the arguments that hold paths; each must be given
    hint: str  # added to a refusal


class FileReads(BaseModel):
    """Tools that return what is in a file or folder. When the path is in a folder the user listed with `raivana
    guard untrusted add`, the runtime guard also counts the call as untrusted input (`_hook_runtime.reads_untrusted`).
    The scan and the policies do not see paths, so nothing changes there."""

    model_config = ConfigDict(extra="forbid")

    tools: dict[str, list[str]]  # tool -> the arguments that hold paths
    recursive: list[str] = []  # tools that also read the folders below that path


class CapabilityManifest(BaseModel):
    model_config = ConfigDict(extra="forbid", populate_by_name=True)

    schema_: Literal["raivana.capability-manifest/v1"] = Field(alias="schema")
    id: str
    title: str
    source: str
    reviewed_against: str  # the release / commit the tool list was checked against
    match: list[str]  # regexes over the URL, package or program that launches the server (case-insensitive)
    names: list[str] = []  # configured server names that identify it when nothing else matches (stored lower case)
    read_only_switches: list[str] = []  # regexes, each matched against one whole setting (see switch_words)
    signed_out: SignedOut | None = None  # browsers only
    local_edits: LocalEdits | None = None
    file_reads: FileReads | None = None
    tools: dict[str, ToolCapability]
    unknown_tool: ToolCapability  # what a tool missing from `tools` is assumed to do (conservative)
    notes: list[str] = []

    @field_validator("id")
    @classmethod
    def _id(cls, v: str) -> str:
        if not re.fullmatch(r"[a-z0-9][a-z0-9\-]{1,40}", v):
            raise ValueError("id: lower-case letters, digits and dashes")
        return v

    @field_validator("names")
    @classmethod
    def _names(cls, v: list[str]) -> list[str]:
        return [n.lower() for n in v]

    @field_validator("match", "read_only_switches")
    @classmethod
    def _regexes(cls, v: list[str]) -> list[str]:
        for p in v:
            re.compile(p)
        return v

    @property
    def public_tools(self) -> set[str]:
        """Tools whose private read is only what a page shows: none when the browser is signed out."""
        public = self.signed_out.public if self.signed_out else []
        return {n for n, t in self.tools.items() if t.reads_private and t.resource_type in public}

    def tool_legs(self, tool: str, read_only: bool = False, signed_out: bool = False) -> set[str]:
        return self.tools[tool].legs_for(read_only) - ({"P"} if signed_out and tool in self.public_tools else set())

    def legs(self, read_only: bool = False, signed_out: bool = False) -> dict[str, list[str]]:
        """leg -> tools that supply it (write tools dropped when a read-only switch is on)."""
        out: dict[str, list[str]] = {leg: [] for leg in LEGS}
        for name in self.tools:
            for leg in self.tool_legs(name, read_only, signed_out):
                out[leg].append(name)
        return {k: v for k, v in out.items() if v}

    def matches(self, blob: str, name: str) -> bool:
        return any(re.search(p, blob, re.I) for p in self.match) or name.lower() in self.names

    def read_only(self, config: dict[str, Any] | str) -> bool:
        """A read-only switch is set in this server's configuration (`args`, `env`, `headers`, `url`), or in one
        command line or URL given as a string."""
        if isinstance(config, str):
            config = {"args": words(config), "url": config if "://" in config else None}
        return read_only_on(config, self.read_only_switches)

    def starts_signed_out(self, config: dict[str, Any]) -> bool:
        return self.signed_out is not None and signed_out(config, self.signed_out.model_dump())

    def to_catalog(self, server: str, read_only: bool = False, vocabulary: str = "guard") -> dict[str, Any]:
        """AuthZEN catalog entries, keyed by the MCP client's tool id `mcp__<server>__<tool>`. `vocabulary="guard"`
        (default) maps onto the bundled trifecta policy; `"manifest"` keeps the manifest's own action names."""
        conv = (lambda t: t.guard_profile()) if vocabulary == "guard" else (lambda t: t.profile())
        server = tool_prefix(server)
        return {f"mcp__{server}__{n}": conv(t.read_only_variant() if read_only else t) for n, t in self.tools.items()}


def manifest_dir() -> Any:
    return resources.files("raivana") / "data" / "manifests"


def load_manifest(path: str | Path) -> CapabilityManifest:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return CapabilityManifest.model_validate(data)


@lru_cache(maxsize=1)
def builtin_manifests() -> tuple[CapabilityManifest, ...]:
    out = []
    for entry in sorted(manifest_dir().iterdir(), key=lambda p: p.name):
        if entry.name.endswith((".yaml", ".yml")):
            out.append(CapabilityManifest.model_validate(yaml.safe_load(entry.read_text(encoding="utf-8"))))
    ids = [m.id for m in out]
    if len(ids) != len(set(ids)):
        raise ValueError(f"duplicate manifest ids: {ids}")
    return tuple(out)


def match_server(name: str, config: dict[str, Any],
                 manifests: tuple[CapabilityManifest, ...] | None = None) -> CapabilityManifest | None:
    """The manifest for a configured MCP server (`command`, `args`, `url`), or None: the likeliest one when
    the launch is unclear. Same code as the runtime guard, which then counts every one it may be."""
    ms = manifests if manifests is not None else builtin_manifests()
    found = pick_manifests(name, config, [{"match": m.match, "names": m.names, "manifest": m} for m in ms])
    return found[0]["manifest"] if found else None


def find_manifest(blob: str, name: str,
                  manifests: tuple[CapabilityManifest, ...] | None = None) -> CapabilityManifest | None:
    """`match_server` for a server given as one command line or URL."""
    return match_server(name, {"command": blob}, manifests)
