# METADATA
# title: Unbounded shell, SQL and filesystem primitives
# description: |
#   Restricts the arguments of tools whose kind (config.tool_profiles) is shell, sql or filesystem. These are
#   gateway-side checks: keep the server-side controls too (a read-only database role, an OS sandbox, a
#   path-confined process), because a gateway sees only the arguments, not what the server does with them.
package mcp.guardrails.primitives

import data.mcp.guardrails.config

profile := object.get(config.tool_profiles, input.resource.id, {})

arguments := object.get(input.context, "arguments", {})

# ---------------------------------------------------------------- shell

command := arguments[profile.command_argument]

# Characters that make a string a shell program rather than one command line.
shell_syntax := `[;&|$<>(){}\x60\\\n]`

command_allowed if {
	is_array(command)
	command[0] in config.allowed_commands
}

command_allowed if {
	is_string(command)
	not regex.match(shell_syntax, command)
	split(trim_space(command), " ")[0] in config.allowed_commands
}

# ---------------------------------------------------------------- sql

sql := lower(trim_space(arguments[profile.sql_argument]))

write_keywords := {
	"insert", "update", "delete", "merge", "upsert", "replace", "drop", "alter", "create", "truncate",
	"grant", "revoke", "copy", "call", "do", "vacuum", "attach", "detach", "pragma", "set", "lock",
	"refresh", "reindex", "cluster", "comment", "into",
}

sql_words := {w | some w in regex.find_n(`[a-z_]+`, sql, -1)}

sql_read_only if {
	regex.match(`^(select|with|show|explain)\b`, sql)
	not regex.match(`;\s*\S`, sql)
	count(sql_words & write_keywords) == 0
}

# ---------------------------------------------------------------- filesystem

path_allowed(path) if {
	is_string(path)
	startswith(path, "/")
	not contains(path, "\u0000")
	not regex.match(`(^|/)\.\.?(/|$)`, path)
	some root in config.allowed_roots
	startswith(path, $"{trim_suffix(root, "/")}/")
}

# ---------------------------------------------------------------- decisions

# METADATA
# description: Only allowlisted executables, and no shell syntax.
deny contains {"code": "shell_command_not_allowlisted", "message": "command is not on the allowlist"} if {
	profile.kind == "shell"
	not command_allowed
}

# METADATA
# description: One read statement per call. Pair with a read-only database role; keyword checks are a backstop.
deny contains {
	"code": "sql_not_read_only",
	"message": "only a single SELECT, WITH, SHOW or EXPLAIN statement is allowed",
} if {
	profile.kind == "sql"
	not sql_read_only
}

# METADATA
# description: Every path argument must sit under an allowed root.
deny contains {
	"code": "path_outside_allowed_roots",
	"message": $"argument {name} is outside the allowed roots",
} if {
	profile.kind == "filesystem"
	some name in profile.path_arguments
	not path_allowed(arguments[name])
}
