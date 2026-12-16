# METADATA
# title: Lethal trifecta session guard (OWASP ASI01)
# description: |
#   Blocks a tool call that would let private data and untrusted input leave the session. The gateway keeps
#   per-session state: context.session.private_data_read and context.session.untrusted_input_seen are set once
#   any earlier call in the session read private data or ingested untrusted content. The call being evaluated
#   adds its own legs from config.tool_profiles.
package mcp.guardrails.trifecta

import data.mcp.guardrails.config

# Unknown tools are treated as having every leg.
default profile := {"reads_private": true, "ingests_untrusted": true, "egress": true}

profile := config.tool_profiles[input.resource.id]

private_in_session if input.context.session.private_data_read == true

private_in_session if profile.reads_private == true

untrusted_in_session if input.context.session.untrusted_input_seen == true

untrusted_in_session if profile.ingests_untrusted == true

egress if profile.egress == true

# METADATA
# description: All three legs present; the egress call is the exfiltration step.
deny contains {
	"code": "lethal_trifecta",
	"message": "egress would combine private data and untrusted input in one session",
} if {
	egress
	private_in_session
	untrusted_in_session
}

# Private data is about to leave the session, with no untrusted input seen: allowed after step-up authentication.
step_up_required if {
	egress
	private_in_session
	not untrusted_in_session
}
