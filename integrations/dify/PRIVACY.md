# Privacy policy

The Raivana Agent Strategy plugin collects no data for its author and sends nothing to its author.

## What leaves Dify

Before each tool call the agent wants to make, the plugin sends one HTTP POST to the decision point URL you configure in the Agent node (`raivana_endpoint`). The request contains:

- the tool's name;
- the arguments the tool would run with;
- the subject ID you configure, or `dify-user` if you leave it empty;
- two true/false flags: whether the run has read private data and whether it has taken in untrusted input.

If you set a bearer token, it is sent in the `Authorization` header. At the start of a run the plugin also sends the same kind of request for each tool call already in the conversation history.

The plugin does not send prompts, model replies, tool results or files.

## Where it goes

Requests go only to the URL you configure, which is normally a `raivana serve-authzen` process that you run on your own network. Whoever operates that server receives the data above. `raivana serve-authzen` logs requests only when started with `--verbose`.

## Storage

The plugin stores nothing. The session flags live in memory for one agent run and are discarded when it ends. The bearer token is stored by Dify as a secret parameter of the Agent node.

## Contact

Open an issue at https://github.com/michaelcgood/raivana/issues.
