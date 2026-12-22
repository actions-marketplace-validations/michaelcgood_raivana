# Raivana for MegaLinter

A [MegaLinter plugin](https://megalinter.io/latest/plugins/) that checks the MCP server configs committed to a
repository. It adds the `REPOSITORY_RAIVANA` linter, which runs `raivana scan` on the repository root.

It reports sets of MCP servers that, loaded into one agent session, can read private data, take in content an
outsider can write, and send data out: the **lethal trifecta** for prompt injection. Each server can be harmless on its
own. A filesystem server, a fetch server and a browser server together let an instruction planted in a web page read a
file and send it out. It also reports plaintext secrets, remote servers over plain `http://`, and unpinned server
packages in those files.

It reads files only. It doesn't start or connect to any MCP server, and it needs no network access or API key.

## Use it

Add the plugin to `.mega-linter.yml`:

```yaml
PLUGINS:
  - https://raw.githubusercontent.com/michaelcgood/raivana/main/integrations/megalinter/mega-linter-plugin-raivana/raivana.megalinter-descriptor.yml
```

To pin it, replace `main` with a release tag from `v0.3.5` on.

The plugin works with every MegaLinter flavor (MegaLinter 9 or later). If you set `ENABLE_LINTERS`, add
`REPOSITORY_RAIVANA` to it. Otherwise the linter runs whenever the repository has one of the files below.

## What it checks

| File | Client |
|---|---|
| `.mcp.json` | Claude Code |
| `.cursor/mcp.json` | Cursor |
| `.vscode/mcp.json` | VS Code |
| `.gemini/settings.json` | Gemini CLI |
| `opencode.json`, `opencode.jsonc`, `.opencode/opencode.json`, `.opencode/opencode.jsonc` | opencode |
| `.kilocode/mcp.json`, `.kilo/mcp.json` | Kilo Code |
| `.kiro/settings/mcp.json` | Kiro |
| `.amazonq/mcp.json` | Amazon Q Developer |
| `.junie/mcp/mcp.json` | JetBrains Junie |
| `.qwen/settings.json` | Qwen Code |
| `.zed/settings.json` | Zed |
| `crush.json`, `.crush.json` | Crush |
| `librechat.yaml` | LibreChat |

JSON files may contain comments and trailing commas. A file that exists but can't be parsed is reported as `RVN007`
(raivana 0.3.9 or later), because its servers could not be checked. Files with other settings and no MCP servers
are read and pass.

The linter is inactive when none of them exists, so adding the plugin costs nothing in repositories without MCP
configs. raivana reads these fixed paths at the repository root and doesn't walk the tree, so `EXCLUDED_DIRECTORIES`
does not apply to it.

| Rule | Severity | SARIF level | Finding |
|---|---|---|---|
| `RVN001` | critical | error | Lethal trifecta. Every server involved is described by a capability manifest. |
| `RVN002` | high | error | Likely lethal trifecta. At least one server's capabilities were guessed from its name and arguments. |
| `RVN003` | high | error | Plaintext secret in an MCP config. Only the location and kind are reported, never the value. |
| `RVN004` | medium | warning | Remote MCP server over plain `http://`. |
| `RVN005` | low | note | MCP server package with no pinned version. |
| `RVN006` | high | error | MCP server package that does not exist on npm or PyPI. Only with `raivana scan --check-packages`. |
| `RVN007` | medium | warning | Config file that can't be parsed, so its servers were not checked (raivana 0.3.9 or later). |

In the text log, trifecta findings are shown with an ID such as `RVN-BE392213`, the tools that give each leg, and the
command that generates a hook blocking that combination at runtime.

## Configuration

The linter fails on any finding. To fail only at a higher severity, add to `.mega-linter.yml`:

```yaml
REPOSITORY_RAIVANA_ARGUMENTS: "--fail-on high" # or medium, critical; "none" to only report
```

Findings below that level still appear in the log and in the SARIF report.

To accept one finding you have reviewed instead of lowering the threshold for all of them, list it in
`.raivana-ignore.yml` at the repository root (raivana 0.3.5 or later; see the
[main README](../../README.md#running-in-ci)):

```yaml
ignore:
  - rule: RVN001
    servers: [playwright]
    reason: Browser automation for e2e tests; the runtime guard blocks egress.
```

It no longer fails the linter, and the SARIF report keeps it marked as suppressed.

Other standard MegaLinter variables apply, such as `REPOSITORY_RAIVANA_DISABLE_ERRORS: true` to report without
failing, or `DISABLE_LINTERS: [REPOSITORY_RAIVANA]`.

## GitHub code scanning

With `SARIF_REPORTER: true`, MegaLinter writes `megalinter-reports/megalinter-report.sarif`, which includes raivana's
results with the config file and line of each finding. Upload it with `github/codeql-action/upload-sarif`:

```yaml
- name: MegaLinter
  uses: oxsecurity/megalinter@v10
  env:
    SARIF_REPORTER: true
    GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
- name: Upload SARIF
  if: success() || failure()
  uses: github/codeql-action/upload-sarif@v4
  with:
    sarif_file: megalinter-reports/megalinter-report.sarif
```

## Native mode

In [MegaLinter native mode](https://megalinter.io/latest/install-native/) (without Docker), raivana is installed with
pip and needs Python 3.10 or later. It runs on Linux, macOS and Windows.

## Outside MegaLinter

The same check is available as a [GitHub Action](../../README.md#running-in-ci), a
[pre-commit hook](../../README.md#running-in-ci), and from any CI with `uvx raivana scan . --fail-on high`.

## Native mode lock

[`raivana.megalinter-native-lock.json`](mega-linter-plugin-raivana/raivana.megalinter-native-lock.json) holds the
hashed requirements of the pinned raivana version and its dependencies, generated by MegaLinter's own lock code. It
lets MegaLinter verify a native install against PyPI hashes.

## Maintaining

The plugin pins a raivana version that is already on PyPI, because the lock is generated from PyPI. After each
release:

1. Set the new version in `install.dockerfile` and `native_install.packages` of the descriptor.
2. Regenerate the lock with a checkout of MegaLinter, using a Python that has MegaLinter's requirements
   (`.config/python/dev/requirements.txt`) and `uv`:

   ```bash
   git clone --depth 1 https://github.com/oxsecurity/megalinter.git /tmp/megalinter
   python scripts/megalinter_plugin.py lock --megalinter /tmp/megalinter
   python scripts/megalinter_plugin.py audit --megalinter /tmp/megalinter
   ```

`audit` runs the same checks as the [MegaLinter plugin catalog](https://megalinter.io/latest/plugins/) on the local
files, and fails unless the required checks pass and the lock matches the descriptor.

## Tests

`tests/test_megalinter_plugin.py` runs the command MegaLinter builds from the descriptor against the fixtures in
[`test/`](test/), checks that the error-count regex matches every rule, and that the activation list matches the
project configs the scan reads. The `megalinter` job of [ci.yml](../../.github/workflows/ci.yml) loads the plugin into
the MegaLinter image and runs it on both fixtures, after the catalog audit.
