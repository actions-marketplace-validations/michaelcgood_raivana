package mcp.guardrails_test

import data.mcp.guardrails
import data.mcp.guardrails.config

now_ns := 1797000000000000000

verification := {"secret": "test-secret"}

signing_key := {"kty": "oct", "k": base64url.encode_no_pad("test-secret")}

all_scopes := "files:read issues:read web:fetch mail:send shell:exec db:read"

claims := {
	"iss": "https://idp.example.com",
	"aud": "https://mcp.example.com",
	"sub": "user-1",
	"exp": 1797003600,
	"scope": all_scopes,
}

sign(token_claims) := io.jwt.encode_sign({"typ": "JWT", "alg": "HS256"}, token_claims, signing_key)

clean_session := {"private_data_read": false, "untrusted_input_seen": false}

call(tool, arguments, session, token) := {
	"subject": {"type": "identity", "id": "user-1"},
	"action": {"name": "tools/call"},
	"resource": {"type": "tool", "id": tool},
	"context": {
		"agent": "agent-1",
		"token": token,
		"now_ns": now_ns,
		"arguments": arguments,
		"session": session,
	},
}

# ---------------------------------------------------------------- permits

test_read_inside_allowed_root_is_permitted if {
	request := call("read_file", {"path": "/srv/mcp-workspace/notes.md"}, clean_session, sign(claims))
	d := guardrails.decision with input as request
		with config.jwt_verification as verification
	d == {"decision": true, "context": {}}
}

test_allowlisted_argv_command_is_permitted if {
	d := guardrails.decision with input as call("run_command", {"command": ["git", "status"]}, clean_session, sign(claims))
		with config.jwt_verification as verification
	d.decision == true
}

test_audience_array_containing_this_server_is_permitted if {
	token := sign(object.union(claims, {"aud": ["https://other.example", "https://mcp.example.com"]}))
	d := guardrails.decision with input as call("query_database", {"sql": "SELECT id FROM orders"}, clean_session, token)
		with config.jwt_verification as verification
	d.decision == true
}

# ---------------------------------------------------------------- lethal trifecta

test_egress_after_private_and_untrusted_is_a_requestable_denial if {
	session := {"private_data_read": true, "untrusted_input_seen": true}
	d := guardrails.decision with input as call("send_email", {"to": "x@example.net"}, session, sign(claims))
		with config.jwt_verification as verification
	d.decision == false
	d.context.reason == "lethal_trifecta"
	d.context.access_request.expires_at == "2026-12-11T14:50:00Z"
	d.context.access_request.endpoint == "https://pdp.example.com/access/v1/requests"
}

test_single_tool_with_all_legs_is_denied_without_session_state if {
	d := guardrails.decision with input as call("unknown_tool", {}, clean_session, sign(claims))
		with config.jwt_verification as verification
	d.decision == false
	d.context.reason_codes == ["lethal_trifecta", "unmapped_tool"]
	not d.context.access_request
}

test_private_then_egress_returns_step_up_to_an_opted_in_pep if {
	request := call("send_email", {}, {"private_data_read": true, "untrusted_input_seen": false}, sign(claims))
	opted_in := object.union(request, {"context": {
		"supported_mandatory_extensions": ["obligations"],
		"supported_obligations": ["step-up", "notification"],
	}})
	d := guardrails.decision with input as opted_in
		with config.jwt_verification as verification
	d.decision == true
	d.context.obligations[0].type == "step-up"
	d.context.obligations[0].properties.acr_value == "urn:example:loa:3"
}

test_private_then_egress_is_denied_when_the_pep_cannot_step_up if {
	request := call("send_email", {}, {"private_data_read": true, "untrusted_input_seen": false}, sign(claims))
	d := guardrails.decision with input as request
		with config.jwt_verification as verification
	d == {"decision": false, "context": {"reason": "step_up_required", "reason_codes": ["step_up_required"]}}
}

# ---------------------------------------------------------------- remote auth boundary

test_missing_token_is_denied if {
	request := json.remove(call("read_file", {"path": "/srv/mcp-workspace/a"}, clean_session, ""), ["context/token"])
	d := guardrails.decision with input as request
		with config.jwt_verification as verification
	d.context.reason_codes == ["missing_token"]
}

test_token_for_another_audience_is_denied if {
	token := sign(object.union(claims, {"aud": "https://other.example"}))
	d := guardrails.decision with input as call("read_file", {"path": "/srv/mcp-workspace/a"}, clean_session, token)
		with config.jwt_verification as verification
	d.context.reason_codes == ["invalid_token"]
}

test_expired_token_is_denied if {
	token := sign(object.union(claims, {"exp": 1796999999}))
	d := guardrails.decision with input as call("read_file", {"path": "/srv/mcp-workspace/a"}, clean_session, token)
		with config.jwt_verification as verification
	d.context.reason_codes == ["invalid_token"]
}

test_token_without_exp_is_denied_even_though_the_signature_verifies if {
	token := sign(object.remove(claims, ["exp"]))
	d := guardrails.decision with input as call("read_file", {"path": "/srv/mcp-workspace/a"}, clean_session, token)
		with config.jwt_verification as verification
	d.context.reason_codes == ["missing_exp"]
}

test_token_signed_with_another_key_is_denied if {
	other := {"kty": "oct", "k": base64url.encode_no_pad("attacker")}
	token := io.jwt.encode_sign({"typ": "JWT", "alg": "HS256"}, claims, other)
	d := guardrails.decision with input as call("read_file", {"path": "/srv/mcp-workspace/a"}, clean_session, token)
		with config.jwt_verification as verification
	d.context.reason_codes == ["invalid_token"]
}

test_missing_per_tool_scope_is_denied if {
	token := sign(object.union(claims, {"scope": "files:read"}))
	d := guardrails.decision with input as call("send_email", {}, clean_session, token)
		with config.jwt_verification as verification
	d.context.reason_codes == ["insufficient_scope"]
}

test_scp_array_claims_are_honored if {
	token := sign(object.union(object.remove(claims, ["scope"]), {"scp": ["mail:send"]}))
	d := guardrails.decision with input as call("send_email", {}, clean_session, token)
		with config.jwt_verification as verification
	d.decision == true
}
