# Adding a connector

1. **Copy the template** `templates/example-connector/` to
   `custom.<provider>/` in your own (private) connectors directory.
   Live configurations belong in your private workspace, not in a public repo.
2. **Fill `connector.yaml`:** id, title, one-line description, API hosts,
   auth scheme. Placeholders out, real *metadata* in — but never a key value.
3. **Write `CONNECTOR.md`:** purpose, tooling (each helper and what it does),
   auth flow, verified operations, operating rules and limits.
4. **Write helpers** in `bin/`: read the credential from the environment,
   check the host against the allow-list, make one bounded request, print
   the result. Never log headers.
5. **Connect securely:** have the user enter the credential through your
   platform's secure entry / vault flow. Never ask for it in chat.
6. **Verify read-only first:** run a harmless list/status call, record what
   was verified (and when) in `CONNECTOR.md`, then enable write operations
   deliberately, with approval gates for anything irreversible.
7. **Scan before sharing:** if any part is ever published, secret-scan the
   tree and strip account names, usernames, personal paths, logs, and state.
