"""Code the generated hook scripts share, written once.

`hooks.py` and `client_guard.py` paste the sections below into the scripts they generate, so everything here is
standard library only and refers to nothing else in raivana. `manifests.py` imports `pick_manifest`, so the scan and
the runtime guard identify a server the same way.
"""

import datetime
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path


def section(name):
    """The source between `# [name]` and `# [/name]` in this file."""
    text = Path(__file__).read_text(encoding="utf-8")
    return text.split("# [" + name + "]\n", 1)[1].split("# [/" + name + "]\n", 1)[0].strip("\n")


# [state]
# ----------------------------------------------------------------------------------------- session state and log
LOCK_WAIT = 5.0  # seconds; below every client's hook timeout, so waiting too long refuses instead of timing out
LOG_MAX = 5 * 1024 * 1024  # bytes; then the log moves to decisions.previous.jsonl and the chain continues
STATE_DAYS = 30  # state files of sessions idle for longer are removed
NO_SESSION_HOURS = 8  # a client that sends no session id gets one state per folder, dropped after this idle time


def private_dir(path):
    """Create `path` for this user only, or refuse it: a folder someone else controls could rewrite the state."""
    import stat
    os.makedirs(path, mode=0o700, exist_ok=True)
    st = os.lstat(path)
    if not stat.S_ISDIR(st.st_mode):
        raise PermissionError("the state directory is not a plain directory: " + path)
    if hasattr(os, "getuid"):
        if st.st_uid != os.getuid():
            raise PermissionError("the state directory belongs to another user: " + path)
        if st.st_mode & 0o022:
            os.chmod(path, 0o700)
    return path


def state_dir():
    override = os.environ.get("RAIVANA_HOOK_STATE_DIR")
    if override:
        return private_dir(override)
    try:
        path = private_dir(os.path.join(os.path.expanduser("~"), ".raivana", "state"))
        if os.access(path, os.W_OK):
            return path
    except OSError:
        pass  # no writable home folder, as in some containers
    user = str(os.getuid()) if hasattr(os, "getuid") else "user"
    return private_dir(os.path.join(tempfile.gettempdir(), "raivana-hook-" + user))


def open_private(path, flags):
    """Open without following a symlink, so a planted link cannot redirect a write."""
    return os.open(path, flags | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0), 0o600)


class Locked:
    """One lock for the state files and the log. Clients run hooks for parallel tool calls at the same time; without
    it, two of them read the same state and one overwrites what the other recorded."""

    def __init__(self, folder):
        self.path = os.path.join(folder, "lock")

    def __enter__(self):
        import errno
        import time
        self.fd = open_private(self.path, os.O_RDWR | os.O_CREAT)
        deadline = time.monotonic() + LOCK_WAIT
        while True:
            try:
                if os.name == "nt":
                    import msvcrt
                    msvcrt.locking(self.fd, msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(self.fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                return self
            except OSError as exc:
                busy = exc.errno in (errno.EAGAIN, errno.EACCES, errno.EWOULDBLOCK, errno.EDEADLK)
                if not busy or time.monotonic() > deadline:
                    os.close(self.fd)
                    raise
                time.sleep(0.01)

    def __exit__(self, *exc):
        if os.name == "nt":
            import msvcrt
            os.lseek(self.fd, 0, os.SEEK_SET)
            msvcrt.locking(self.fd, msvcrt.LK_UNLCK, 1)
        os.close(self.fd)  # releases the POSIX lock


def last_hash(path):
    """(hash of the last log line, whether the file ends in a newline), reading only the end of the file."""
    try:
        fd = open_private(path, os.O_RDONLY)
    except FileNotFoundError:
        return "0" * 64, True
    with os.fdopen(fd, "rb") as fh:
        size = fh.seek(0, os.SEEK_END)
        fh.seek(max(0, size - 65536))
        tail = fh.read()
    lines = tail.splitlines()
    if not lines:
        return "0" * 64, True
    try:
        prev = json.loads(lines[-1])["hash"]
    except (ValueError, KeyError, TypeError):  # a torn or edited line: chain over its bytes, so it stays visible
        prev = hashlib.sha256(lines[-1]).hexdigest()
    return prev, tail.endswith(b"\n")


def log(folder, entry):
    """Append one decision, chained to the previous line. Call it with the lock held."""
    path = os.path.join(folder, "decisions.jsonl")
    prev, complete = last_hash(path)
    if os.path.exists(path) and os.path.getsize(path) > LOG_MAX:
        os.replace(path, os.path.join(folder, "decisions.previous.jsonl"))
        complete = True
    entry["prev"] = prev
    entry["hash"] = hashlib.sha256((prev + json.dumps(entry, sort_keys=True)).encode()).hexdigest()
    line = ("" if complete else "\n") + json.dumps(entry, sort_keys=True) + "\n"
    with os.fdopen(open_private(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND), "ab") as fh:
        fh.write(line.encode())


def load_state(folder, path, max_idle):
    """This session's record, or a clean one. Unreadable state raises, which refuses the call."""
    import time
    now = time.time()
    try:
        fd = open_private(path, os.O_RDONLY)
    except FileNotFoundError:
        for name in os.listdir(folder):  # a new session: a good moment to drop long-finished ones
            old = os.path.join(folder, name)
            if re.fullmatch(r"[0-9a-f]{16}\.json", name) and now - os.lstat(old).st_mtime > STATE_DAYS * 86400:
                os.unlink(old)
        return {"P": [], "U": []}
    with os.fdopen(fd, encoding="utf-8") as fh:
        if max_idle and now - os.fstat(fh.fileno()).st_mtime > max_idle:
            return {"P": [], "U": []}
        return json.load(fh)


def save_state(folder, path, state):
    fd, tmp = tempfile.mkstemp(prefix=".state-", dir=folder)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(state, fh)
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise


def decide(session, cwd, label, legs, finding):
    """None to allow, or the reason to refuse. Records the call and what it brought into the session."""
    max_idle = 0
    if not session:
        session, max_idle = "no-session:" + os.path.abspath(cwd or "."), NO_SESSION_HOURS * 3600
    sid = hashlib.sha256(session.encode()).hexdigest()[:16]
    folder = state_dir()
    path = os.path.join(folder, sid + ".json")
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    entry = {"ts": now, "session": sid, "tool": label, "legs": sorted(legs), "finding": finding}
    with Locked(folder):
        state = load_state(folder, path, max_idle)
        # what the session held before this call, plus this call's own private read; this call's untrusted input
        # arrives in its response, after the egress decision, so it cannot have steered this call
        held = {k for k in ("P", "U") if state.get(k)} | (set(legs) & {"P"})
        if "E" in legs and {"P", "U"} <= held:
            log(folder, dict(entry, decision="deny", rule="no-egress-after-private-and-untrusted"))
            return ("Blocked by raivana (" + str(finding) + "): this session already holds private data (from "
                    + (state.get("P") or [label])[0] + ") and untrusted input (from "
                    + (state.get("U") or [label])[0] + "), and " + label + " can send data out. Policy: no egress "
                    "once a session holds both (lethal trifecta). Start a new session for this step, or ask the "
                    "user to change the policy.")
        for k in ("P", "U"):
            if k in legs and label not in state.setdefault(k, []):
                state[k].append(label)
        save_state(folder, path, state)
        log(folder, dict(entry, decision="allow", rule="no-trifecta-yet"))
    return None
# [/state]


# [match]
# ----------------------------------------------------------------------------------------- which server is it
# Programs that launch a server named by an argument, with the subcommands that come before that argument.
LAUNCHERS = {"npx": (), "bunx": (), "pnpx": (), "uvx": (), "node": (), "tsx": (), "python": (), "py": (),
             "npm": ("exec", "x"), "pnpm": ("dlx", "exec"), "yarn": ("dlx",), "bun": ("x", "run"),
             "deno": ("run",), "uv": ("run", "tool"), "pipx": ("run",), "docker": ("run", "container"),
             "podman": ("run", "container")}
# Launcher options whose value says what is launched, and options whose value does not.
NAMING = ("--directory", "--project", "--from", "--package", "--spec")
VALUED = {
    "docker": ("-v", "--volume", "--mount", "-e", "--env", "--env-file", "--name", "-w", "--workdir", "--network",
               "--net", "-l", "--label", "-p", "--publish", "-u", "--user", "--entrypoint", "--platform", "--pull",
               "--add-host", "-m", "--memory", "--cpus", "--gpus", "--restart", "-h", "--hostname"),
    "uv": ("--with", "--python", "-p", "--index", "--index-url", "--extra-index-url", "--env-file", "--extra",
           "--group"),
    "npx": ("--registry", "--cache", "--loglevel", "--userconfig", "--prefix"),
    "node": ("-r", "--require", "--import", "--loader", "--env-file"),
    "python": ("-W", "-X"),
}
VALUED["podman"], VALUED["uvx"], VALUED["py"] = VALUED["docker"], VALUED["uv"], VALUED["python"]
VALUED["npm"] = VALUED["npx"]
# Bridges that start or reach the server named in the rest of the command line.
BRIDGES = ("mcp-remote", "supergateway", "mcp-proxy")


def words(text):
    import shlex
    try:
        return [w.strip("\"'") for w in shlex.split(text, posix=False)]
    except ValueError:
        return text.split()


def program(path):
    name = re.split(r"[\\/]", path)[-1].lower()
    name = re.sub(r"\.(exe|cmd|bat|ps1)$", "", name)
    return "python" if re.fullmatch(r"python[\d.]*w?", name) else name


def launch_target(argv):
    """The words of a command line that name the server, best first. Arguments meant for the server itself, such as
    the folders a filesystem server may read, are left out: a folder can be called anything."""
    if not argv:
        return []
    prog, rest = program(argv[0]), argv[1:]
    if prog == "cmd":
        return launch_target([a for a in rest if a.lower() not in ("/c", "/s", "/d", "/q")])
    if prog in ("env", "sudo"):
        while rest and (rest[0].startswith("-") or re.match(r"\w+=", rest[0])):
            rest = rest[1:]
        return launch_target(rest)
    if prog in ("bash", "sh", "zsh") and len(rest) > 1 and re.fullmatch(r"-\w*c", rest[0]):
        return launch_target(words(rest[1]))
    if prog not in LAUNCHERS:
        return [argv[0]]
    named, i = [], 0
    while i < len(rest):
        arg = rest[i]
        flag, eq, value = arg.partition("=")
        if arg.startswith("-") and arg != "--":
            takes_name = flag in NAMING or (flag == "-p" and prog in ("npx", "npm"))
            if prog == "python" and flag == "-m":
                return rest[i + 1:i + 2]
            if eq:
                if takes_name:
                    named.append(value)
            elif takes_name:
                named += rest[i + 1:i + 2]
                i += 1
            elif flag in VALUED.get(prog, ()):
                i += 1
        elif arg != "--" and arg not in LAUNCHERS[prog]:
            if program(arg) in LAUNCHERS:  # uv run python -m server
                return launch_target(rest[i:]) + named
            if any(b in arg for b in BRIDGES):
                return [arg] + [w for a in rest[i + 1:] for w in words(a)]
            return [arg] + named
        i += 1
    return named


def pick_manifest(name, cfg, catalog):
    """The catalog entry for a configured server, or None. In order: what its URL or command launches; the name it
    is configured under; and, for a launcher this code does not know, any argument that is not a path."""
    def hit(word):
        ends = [(m.end(), -i) for i, c in enumerate(catalog) for p in c["match"] for m in re.finditer(p, word, re.I)]
        return catalog[-max(ends)[1]] if ends else None  # the last match: in a path, that is the program

    args = cfg.get("args") or []
    args = [args] if isinstance(args, str) else [str(a) for a in args]
    command = cfg.get("command") or ""
    if isinstance(command, list):
        argv = [str(c) for c in command] + args
    else:
        argv = ([str(command)] if args else words(str(command))) + args
    urls = [str(cfg[k]) for k in ("url", "serverUrl", "httpUrl", "package") if cfg.get(k)]
    for word in urls + launch_target(argv):
        found = hit(word)
        if found:
            return found
    for c in catalog:
        if name.lower() in c["names"]:
            return c
    rest = [a for a in argv if not re.match(r"[/~.\\]|[A-Za-z]:[\\/]", a)] if argv and \
        program(argv[0]) not in LAUNCHERS else []
    for word in [name] + rest:
        found = hit(word)
        if found:
            return found
    return None
# [/match]
