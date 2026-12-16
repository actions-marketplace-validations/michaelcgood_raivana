# METADATA
# title: MCP tool-call decision (AuthZEN evaluation response)
# description: |
#   Entry point for a gateway acting as the policy enforcement point. The input is an AuthZEN access
#   evaluation request in the shape the COAZ-MCP binding produces for tools/call (subject from the token's sub,
#   action tools/call, resource the tool), with gateway context: the raw bearer token, the call's arguments,
#   session state, and the obligations the PEP supports. The output is an AuthZEN decision. A step-up
#   obligation (AuthZEN Obligations Core, standard type step-up) is returned only to a PEP that opted in;
#   otherwise the request is denied. A lethal-trifecta denial is requestable: it carries an access_request
#   hint (AuthZEN Access Request and Approval Profile) so a human can approve and the PEP can re-evaluate.
# entrypoint: true
package mcp.guardrails

import data.mcp.guardrails.auth
import data.mcp.guardrails.config
import data.mcp.guardrails.primitives
import data.mcp.guardrails.trifecta

denials := (auth.deny | primitives.deny) | trifecta.deny

reason_codes := sort([d.code | some d in denials])

obligations_supported if {
	"obligations" in input.context.supported_mandatory_extensions
	"step-up" in input.context.supported_obligations
}

step_up := {
	"type": "step-up",
	"id": "step-up-before-egress",
	"properties": {"acr_value": config.step_up_acr, "amr_values": ["mfa"]},
}

now_ns := object.get(input.context, "now_ns", time.now_ns())

access_request := {
	"endpoint": config.access_request_endpoint,
	"template": "lethal_trifecta_egress",
	"expires_at": time.format(now_ns + config.access_request_ttl_ns),
	"display": {
		"title": "Approve this outbound tool call",
		"description": "This session read private data and untrusted content; a person must approve the egress.",
	},
}

deny_context := {"reason": reason_codes[0], "reason_codes": reason_codes, "access_request": access_request} if {
	reason_codes == ["lethal_trifecta"]
}

deny_context := {"reason": reason_codes[0], "reason_codes": reason_codes} if {
	count(reason_codes) > 0
	reason_codes != ["lethal_trifecta"]
}

default decision := {"decision": false, "context": {"reason": "no_decision"}}

decision := {"decision": false, "context": deny_context} if count(denials) > 0

decision := {"decision": true, "context": {}} if {
	count(denials) == 0
	not trifecta.step_up_required
}

decision := {"decision": true, "context": {"obligations": [step_up]}} if {
	count(denials) == 0
	trifecta.step_up_required
	obligations_supported
}

decision := {"decision": false, "context": {"reason": "step_up_required", "reason_codes": ["step_up_required"]}} if {
	count(denials) == 0
	trifecta.step_up_required
	not obligations_supported
}
