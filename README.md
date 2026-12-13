# Custom Connectors — Pattern & Catalogue

By **Suraj Singh** ([@surajvs2710-stack](https://github.com/surajvs2710-stack)).

An explain-only catalogue of the *custom connector* pattern used to give an
AI agent safe, documented access to an external service that has no bundled
connector. This repository contains **no live connector configurations, no
account details, and no credentials** — only the structure, a generic
template, and the rules that keep credentials out of code and chat.

## The pattern

Each connector is a small, self-describing directory:

```
custom.<provider>/
├── connector.yaml   # identity, hosts, auth scheme (names only, never values)
├── CONNECTOR.md     # purpose, tooling, auth flow, operating rules
└── bin/             # small helper CLIs that call the provider's API
```

- **`connector.yaml`** declares what the connector is: an id, a human title,
  a one-line description, the API hosts it may talk to, and the auth scheme
  (for example an API key sent as a bearer header). It never contains a key.
- **`CONNECTOR.md`** is the operating manual an agent reads before use:
  purpose, available tooling, how authentication is obtained, verified
  operations, and operating rules / limits.
- **`bin/` helpers** are thin clients. They read the credential from the
  environment or a secure credential store at call time, make one bounded
  request, and print the result. They never hard-code, log, or echo secrets.

## Credential flow (the important part)

1. The user enters a credential only through a **secure entry flow**
   (a vault / secure capture page), never in chat and never in a file in
   this pattern.
2. The connector metadata records only the *scheme* (e.g. `api_key`,
   bearer header) and the host allow-list — never the value.
3. At call time the runtime injects the credential into the helper's
   environment (or a surrogate-token proxy adds the header), so agent code
   and logs never see the raw secret.
4. Helpers fail closed: missing credential, unexpected host, or a
   rate-limit response stops the call instead of retrying blindly.

## Service categories this pattern covers

Generically, the pattern has been used for categories such as:

- LLM / inference APIs (chat-completion style providers)
- Notebook / GPU compute platforms
- Cloud provider APIs
- Other REST services with API-key or OAuth authentication

Specific live connectors, accounts, and configurations are intentionally
not listed here.

## Start from the template

Copy [`templates/example-connector/`](templates/example-connector/), rename
`example` to your provider, fill in the placeholders, and follow
[`docs/ADDING_A_CONNECTOR.md`](docs/ADDING_A_CONNECTOR.md).

## Safety rules

- Never commit `.env` files, keys, tokens, session state, or logs.
- Never put a credential in `connector.yaml`, `CONNECTOR.md`, code, or chat.
- Allow-list hosts; a helper should refuse any other destination.
- Respect provider rate limits — a 429 is a hard stop, not a retry loop.
- Keep one connector per provider/account boundary so revocation is clean.

## Licence

MIT — see [LICENSE](LICENSE).
