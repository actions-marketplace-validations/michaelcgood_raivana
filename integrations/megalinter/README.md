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

To pin it, replace `main` with a release tag from `v0.3.5` on. Each release updates the raivana version the plugin
installs.

The plugin works with every MegaLinter flavor (MegaLinter 9 or later). If you set `ENABLE_LINTERS`, add
`REPOSITORY_RAIVANA` to it. Otherwise the linter runs whenever the repository has one of the files below.

## What it checks

| File | Client |
|---|---|
| `.mcp.json` | Claude Code |
| `.cursor/mcp.json` | Cursor |
| `.vscode/mcp.json` | VS Code (JSONC: comments and trailing commas are fine) |
| `.gemini/settings.json` | Gemini CLI, only when it has `mcpServers` |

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

In the text log, trifecta findings are shown with an ID such as `RVN-BE392213`, the tools that give each leg, and the
command that generates a hook blocking that combination at runtime.

## Configuration

The linter fails on any finding. To fail only at a higher severity, add to `.mega-linter.yml`:

```yaml
REPOSITORY_RAIVANA_ARGUMENTS: "--fail-on high" # or medium, critical; "none" to only report
```

Findings below that level still appear in the log and in the SARIF report.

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

## Tests

`tests/test_megalinter_plugin.py` runs the command MegaLinter builds from the descriptor against the fixtures in
[`test/`](test/), checks that the error-count regex matches every rule, and that the activation list matches the
project configs the scan reads. The `megalinter` job of [ci.yml](../../.github/workflows/ci.yml) loads the plugin into
the MegaLinter image and runs it on both fixtures.
