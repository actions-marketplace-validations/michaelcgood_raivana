# METADATA
# title: MCP guardrail settings
# description: |
#   The only file to edit for a deployment. The trifecta, auth and primitives packages read every
#   setting from here.
package mcp.guardrails.config

# Resource identifier (RFC 8707) of the MCP server behind the gateway. Access tokens must carry it in aud.
resource := "https://mcp.example.com"

# Expected token issuer.
issuer := "https://idp.example.com"

# Key material for io.jwt.decode_verify: {"cert": "<JWKS or PEM>"} for RS/ES/PS tokens, {"secret": "..."} for HS.
jwt_verification := {"cert": "REPLACE_WITH_THE_ISSUER_JWKS"}

# Scope each tool requires. A tool missing from this map is denied (fail closed).
tool_scopes := {
	"read_file": "files:read",
	"search_issues": "issues:read",
	"fetch_url": "web:fetch",
	"send_email": "mail:send",
	"run_command": "shell:exec",
	"query_database": "db:read",
}

# Capability profile per tool: the lethal-trifecta legs it contributes and, for unbounded primitives, its kind and
# the arguments that carry a path, a command or SQL text. A tool missing from this map is treated as having all
# three legs (fail closed).
tool_profiles := {
	"read_file": {"reads_private": true, "kind": "filesystem", "path_arguments": ["path"]},
	"search_issues": {"reads_private": true, "ingests_untrusted": true},
	"fetch_url": {"ingests_untrusted": true},
	"send_email": {"egress": true},
	"run_command": {"egress": true, "kind": "shell", "command_argument": "command"},
	"query_database": {"reads_private": true, "kind": "sql", "sql_argument": "sql"},
}

# Executables a shell tool may start. Arguments are passed as an argv array or a string without shell syntax.
allowed_commands := {"git", "ls", "cat", "rg"}

# Directories filesystem tools may touch. Paths must be absolute and normalized; ".." segments are refused.
allowed_roots := ["/srv/mcp-workspace"]

# Authentication context class the subject must reach before private data leaves the session (step-up obligation).
step_up_acr := "urn:example:loa:3"

# Where a PEP submits an access request for a requestable denial (AuthZEN Access Request and Approval Profile).
access_request_endpoint := "https://pdp.example.com/access/v1/requests"

# How long a requestable-denial hint stays valid, in nanoseconds (10 minutes).
access_request_ttl_ns := 600000000000
