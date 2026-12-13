# Architecture

## Pieces

| Piece | Role | Contains secrets? |
|---|---|---|
| `connector.yaml` | Identity, description, host allow-list, auth *scheme* | Never |
| `CONNECTOR.md` | Purpose, tooling, auth flow, operating rules for the agent | Never |
| `bin/*` helpers | Thin API clients; credential injected via environment | Reads at call time only |
| Secure credential store | Holds the actual credential; user enters it via secure entry | Yes — outside the repo |
| Runtime / proxy | Injects the credential (env var or surrogate header) per call | Transiently |

## Request flow

```
user ──secure entry──▶ credential store
agent ──reads──▶ CONNECTOR.md + connector.yaml   (what exists, what's allowed)
agent ──runs──▶ bin/helper ──env credential──▶ provider API (allow-listed host)
helper ──prints──▶ result (never the credential)
```

## Design choices

- **Docs-first:** an agent must be able to learn purpose, limits, and rules
  from `CONNECTOR.md` before making any call.
- **Scheme, not value:** metadata names the auth scheme so tooling can wire
  injection generically, while the value stays in the vault.
- **Host allow-list:** helpers refuse destinations outside the declared
  hosts, which bounds where a credential can ever be sent.
- **Fail closed:** missing credential, unexpected host, or HTTP 429 stops
  the operation. Rate limits are a hard stop for that provider.
- **One boundary per connector:** separate directories per provider/account
  so access can be revoked or rotated independently.
- **Thin helpers:** standard-library clients that do one bounded job and
  print machine-readable output; no state, no caching of secrets.
