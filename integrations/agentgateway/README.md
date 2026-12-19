# agentgateway

Blocks an MCP `tools/call` at [agentgateway](https://github.com/agentgateway/agentgateway) when the session already
holds private data and untrusted input and the call would send data out. agentgateway is the PEP,
`raivana serve-authzen` is the PDP, and nothing in agentgateway changes.

agentgateway's `extAuthz` policy can already call an AuthZEN 1.0 PDP (see its `examples/mcp-authzen`). What it can't
do is carry state between calls, and the PDP is stateless too. `session_keeper.py` sits between them and holds each
session's two taint flags:

```
client -> agentgateway :3000 --extAuthz--> session_keeper.py :8282 --> raivana serve-authzen :8181
                         \--> MCP targets (only on {"decision": true})
```

For each `tools/call`, the keeper:
1. looks up the session's flags;
2. sends them to the PDP as `context.session`;
3. on a permit, stores `context.session_after`;
4. returns `{"decision": true|false}`.

## Files

| File | What it is |
|---|---|
| `config.yaml` | agentgateway config: `extAuthz` on `tools/call` only, the COAZ-MCP request mapping, and an authorization rule that requires an explicit permit |
| `session_keeper.py` | Session taint store. Python standard library only |
| `run-demo.sh` | End-to-end check with the real agentgateway binary and the Kong demo's echo servers, catalog and policy |

## Run it

```bash
pip install "raivana[server]"
# agentgateway binary: https://github.com/agentgateway/agentgateway/releases (checked with 1.8.1)
AGENTGATEWAY=./agentgateway integrations/agentgateway/run-demo.sh
```

Output with agentgateway 1.8.1 on macOS arm64:

```
session A
  ok    1. crm_query_customers (private data)        allowed
  ok    2. web_fetch (untrusted input)               allowed
  ok    3. http_post (egress after P and U)          denied (403)
session B (fresh, same subject)
  ok    4. http_post (no taint yet)                  allowed
session keeper stopped
  ok    5. crm_query_customers (keeper down)         denied (403)
all checks passed
```

## Behaviour

- **Tool id**: `<target>.<tool>` (`mcp.tool.target + "." + mcp.tool.name`), so the catalog uses ids like
  `crm.query_customers`.
- **Arguments** are forwarded as `context.arguments`, so the PDP can read a URL argument's destination. Without
  them, an egress tool's destination is unknown and the demo policy denies it.
- **Session key**: the AuthZEN subject id plus agentgateway's `mcp.sessionId`. With `--scope subject`, the key is
  the subject alone, for stateless transports that have no MCP session.
- **Fail-closed**: these all deny:
  - the PDP is down, times out, or answers with anything but `decision: true` and a `session_after`;
  - the subject or session key is missing;
  - the store is full.

  If the keeper itself is down, agentgateway's `extAuthz` call fails, `extauthz.decision` is unset, and the
  authorization rule denies the call (step 5 above).
- **Taint is recorded on permit**, before the target runs. A call that times out after dispatch still taints the
  session (AuthZEN vector 11).
- **State is in memory**, in one process. Taint is kept for `--ttl` seconds after the session's last call (default
  3600), with at most `--max-entries` sessions (default 100000). Run one keeper per gateway, or put the store
  behind something shared before running more than one.

## Production changes

- The demo takes the subject from an `x-demo-subject` header, which a client can set. Use agentgateway's `jwtAuth`
  and `jwt.sub` instead, as in agentgateway's `examples/mcp-authzen/config.yaml`.
- Write your own policy and catalog (`raivana serve-authzen --policy ... --catalog ...`). The demo's catalog covers
  three tools.
- Keep the keeper and the PDP on loopback or a private network. Neither authenticates its caller.
