# METADATA
# title: Remote auth boundary (aud, exp, per-tool scope)
# description: |
#   Verifies the caller's bearer token at the gateway, inbound, before any tool runs: signature, issuer,
#   audience bound to this server (RFC 8707), a present and unexpired exp, and the scope config.tool_scopes
#   requires for the tool. Signature, iss, aud and exp are checked by io.jwt.decode_verify; the explicit
#   claim checks also refuse tokens that omit aud or exp, which the verifier alone would accept.
package mcp.guardrails.auth

import data.mcp.guardrails.config

tool := input.resource.id

token := input.context.token

constraints := object.union(config.jwt_verification, {
	"iss": config.issuer,
	"aud": config.resource,
	"time": object.get(input.context, "now_ns", time.now_ns()),
})

verification := io.jwt.decode_verify(token, constraints)

valid if verification[0] == true

claims := verification[2] if valid

granted contains scope if some scope in split(claims.scope, " ")

granted contains scope if some scope in claims.scp

# METADATA
# description: No bearer token on the request.
deny contains {"code": "missing_token", "message": "no bearer token"} if not token

# METADATA
# description: Bad signature, wrong issuer, wrong audience, or expired.
deny contains {"code": "invalid_token", "message": "token failed signature, iss, aud or exp verification"} if {
	token
	not valid
}

# METADATA
# description: The verifier accepts a token without aud or exp; this pack does not.
deny contains {"code": "missing_aud", "message": "token has no aud claim"} if {
	valid
	not claims.aud
}

deny contains {"code": "missing_exp", "message": "token has no exp claim"} if {
	valid
	not claims.exp
}

# METADATA
# description: Fail closed for tools with no scope mapping.
deny contains {"code": "unmapped_tool", "message": $"no scope is mapped for tool {tool}"} if {
	not config.tool_scopes[tool]
}

# METADATA
# description: The token lacks the scope this tool requires.
deny contains {
	"code": "insufficient_scope",
	"message": $"tool {tool} requires scope {config.tool_scopes[tool]}",
} if {
	valid
	not config.tool_scopes[tool] in granted
}
