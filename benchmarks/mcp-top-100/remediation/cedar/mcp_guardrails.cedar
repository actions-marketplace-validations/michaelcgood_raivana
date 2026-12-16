// MCP tool-call guardrails: Cedar policies. Deny by default; one permit, then forbids that override it.
// Each policy id below appears in the decision's diagnostics, so the gateway can map a denial to a reason code,
// a step-up challenge, or an access request.

// (b) Remote auth boundary: a verified token from the expected issuer, audience-bound to this server, unexpired,
// carrying the scope this tool requires. Replace the issuer and resource identifier with your own.
@id("permit-verified-scoped-call")
permit (
  principal is Mcp::User,
  action == Mcp::Action::"tools/call",
  resource is Mcp::Tool
)
when {
  context.token.verified &&
  context.token.iss == "https://idp.example.com" &&
  context.token.aud.contains("https://mcp.example.com") &&
  context.token has exp &&
  context.token.exp > context.now &&
  context.token.scopes.contains(resource.required_scope)
};

// (a) Lethal trifecta: no egress once the session (or this tool) holds both private data and untrusted input.
// Requestable: the gateway can offer an access request to a human approver and re-evaluate afterwards.
@id("forbid-lethal-trifecta")
forbid (
  principal,
  action == Mcp::Action::"tools/call",
  resource is Mcp::Tool
)
when {
  resource.egress &&
  (resource.reads_private || context.session.private_data_read) &&
  (resource.ingests_untrusted || context.session.untrusted_input_seen)
};

// (a) Private data leaving the session with no untrusted input seen: allowed only after step-up authentication.
// The gateway answers this denial with a step-up challenge and re-evaluates with the new acr.
@id("forbid-egress-without-step-up")
forbid (
  principal,
  action == Mcp::Action::"tools/call",
  resource is Mcp::Tool
)
when {
  resource.egress &&
  (resource.reads_private || context.session.private_data_read) &&
  !(resource.ingests_untrusted || context.session.untrusted_input_seen) &&
  !(context.token has acr && context.token.acr == "urn:example:loa:3")
};

// (c) Shell tools: only allowlisted executables, and no shell syntax in the command line.
@id("forbid-shell-outside-allowlist")
forbid (
  principal,
  action == Mcp::Action::"tools/call",
  resource is Mcp::Tool
)
when { resource.kind == "shell" }
unless {
  context.args has command &&
  resource.allowed_commands.contains(context.args.command) &&
  context.args has shell_syntax &&
  !context.args.shell_syntax
};

// (c) SQL tools: exactly one read statement. Keep a read-only database role behind the server as well.
@id("forbid-non-read-sql")
forbid (
  principal,
  action == Mcp::Action::"tools/call",
  resource is Mcp::Tool
)
when { resource.kind == "sql" }
unless {
  context.args has sql_statement_kind &&
  ["select", "with", "show", "explain"].contains(context.args.sql_statement_kind) &&
  context.args has sql_statement_count &&
  context.args.sql_statement_count == 1
};

// (c) Filesystem tools: normalized absolute paths under the workspace root only.
@id("forbid-path-outside-workspace")
forbid (
  principal,
  action == Mcp::Action::"tools/call",
  resource is Mcp::Tool
)
when { resource.kind == "filesystem" }
unless {
  context.args has path &&
  context.args.path like "/srv/mcp-workspace/*" &&
  !(context.args.path like "*/../*") &&
  !(context.args.path like "*/..") &&
  !(context.args.path like "*/./*")
};
