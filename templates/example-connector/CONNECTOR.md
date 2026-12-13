# Example

## Purpose
What this connector is for, in one or two sentences.

## Tooling
- `bin/example.py` — thin client; subcommands listed by `--help`.

## Auth
API key, sent as a bearer header. The user enters the key through the
secure credential flow; it is injected into the helper's environment as
`EXAMPLE_API_KEY` at call time. The key never appears in this directory,
in code, or in chat.

## Operating Rules
- Only call the allow-listed host (`api.example.com`).
- A 429 / rate-limit response is a hard stop — do not retry in a loop.
- Read-only operations first; write operations need explicit approval.
- Never print or log request headers.

## Verified
- (Record each operation you actually verified, with the date.)
