# AGENTS.md

Guidance for AI agents working in this repository.

- This is an explain-only catalogue + template. Do not add live connector
  configurations, account names, usernames, or credentials of any kind.
- Examples must use obvious placeholders (`example`, `YOUR_API_KEY`,
  `api.example.com`) — never real values.
- Helpers read credentials from the environment at call time; never
  hard-code, print, or log a secret.
- Keep docs accurate: describe only the pattern shown in `templates/`.
  Do not invent metrics, counts, or provider claims.
- Before committing, run a secret scan over the tree and confirm it is clean.
