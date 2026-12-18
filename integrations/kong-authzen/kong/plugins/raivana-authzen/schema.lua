-- Configuration schema for the raivana-authzen Kong plugin.
local typedefs = require "kong.db.schema.typedefs"

return {
  name = "raivana-authzen",
  fields = {
    { consumer = typedefs.no_consumer },
    { protocols = typedefs.protocols_http },
    { config = {
        type = "record",
        fields = {
          -- Policy decision point: base URL of `raivana serve-authzen` (or any AuthZEN 1.0 PDP).
          { authzen_url = typedefs.url { required = true, default = "http://127.0.0.1:8080" } },
          { timeout_ms = { type = "integer", required = true, default = 1000, between = { 1, 60000 } } },
          { ssl_verify = { type = "boolean", required = true, default = true } },
          -- PDP unreachable, timed out or returned an invalid answer: false = 503 (fail closed), true = allow.
          { fail_open = { type = "boolean", required = true, default = false } },

          -- Subject: the authenticated Kong consumer, a request header, or a claim of a JWT that an
          -- authentication plugin (for example Kong's `jwt` plugin) has already verified.
          { subject_source = { type = "string", required = true, default = "consumer",
                               one_of = { "consumer", "header", "jwt_claim" } } },
          { subject_header = typedefs.header_name { required = true, default = "X-Subject-Id" } },
          { subject_claim = { type = "string", required = true, default = "sub" } },
          { subject_type = { type = "string", required = true, default = "user" } },
          -- jwt_claim / delegation: only use a token that Kong's `jwt` plugin verified on this request.
          -- Set to false only behind another component that verifies the bearer token's signature.
          { jwt_require_verified = { type = "boolean", required = true, default = true } },
          -- Send the token's aud / exp / act claims as AuthZEN context.delegation (the PDP checks them).
          { delegation_from_jwt = { type = "boolean", required = true, default = false } },

          -- Resource: the MCP server this route fronts (default: the Kong service name) and how a tool
          -- name becomes the resource id the PDP's catalog knows.
          { mcp_server = { type = "string" } },
          { tool_id_template = { type = "string", required = true, default = "{server}.{tool}" } },
          -- Send tools/call arguments to the PDP (needed to classify URL destinations).
          { forward_arguments = { type = "boolean", required = true, default = true } },
          -- JSON-RPC methods that carry no tool authority and pass without a decision. They still need a
          -- subject: a caller this plugin would refuse with 401 is refused for these too.
          { passthrough_methods = { type = "array", required = true, elements = { type = "string" },
                                    default = { "initialize", "notifications/initialized", "ping" } } },

          -- Session taint (private data / untrusted input) is kept by the gateway, never taken from the client.
          { session_scope = { type = "string", required = true, default = "header",
                              one_of = { "header", "subject" } } },
          { session_header = typedefs.header_name { required = true, default = "Mcp-Session-Id" } },
          { require_session = { type = "boolean", required = true, default = false } },
          { session_dict = { type = "string", required = true, default = "raivana_authzen" } },
          { session_ttl = { type = "integer", required = true, default = 3600, between = { 1, 604800 } } },

          -- Decision metadata: added to the upstream request on permit and to the response on deny.
          { forward_decision_headers = { type = "boolean", required = true, default = false } },
          { decision_header_prefix = { type = "string", required = true, default = "X-Raivana-Authz-" } },
        },
      },
    },
  },
}
