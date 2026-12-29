# Nostr llms.txt

Context files for coding agents that need to build Nostr applications in one shot. Each guide is written for LLMs: protocol constraints first, then current SDK calls.

Start with the index:

- [`llms.txt`](llms.txt) — curated list of guides, following the [llmstxt.org](https://llmstxt.org/) format
- [`llms-full.txt`](llms-full.txt) — concatenated bundle of every guide

## Copy-paste URLs

Raw GitHub URLs work in Cursor, Claude, and other agents that can fetch text:

```text
https://raw.githubusercontent.com/nostr-net/llms/main/llms.txt
https://raw.githubusercontent.com/nostr-net/llms/main/llms-full.txt
https://raw.githubusercontent.com/nostr-net/llms/main/nips/core-llms.txt
https://raw.githubusercontent.com/nostr-net/llms/main/typescript/nostr-tools-llms.txt
https://raw.githubusercontent.com/nostr-net/llms/main/typescript/ndk-llms.txt
```

## Use with coding agents

### Cursor

1. Open Cursor Settings → Indexing & Docs, or add a docs source.
2. Add `https://raw.githubusercontent.com/nostr-net/llms/main/llms.txt`.
3. Ask the agent to follow that index and fetch the SDK guide that matches the language.

You can also paste a guide URL into chat:

```text
Use https://raw.githubusercontent.com/nostr-net/llms/main/nips/core-llms.txt
and https://raw.githubusercontent.com/nostr-net/llms/main/typescript/nostr-tools-llms.txt
to build a small Nostr client that publishes a kind 1 note.
```

### Claude

Attach or fetch `llms.txt`, then ask Claude to open only the linked guides it needs. For a single prompt, attach `llms-full.txt`.

### Other agents

Give the agent `llms.txt` as the table of contents. Agents should fetch individual guides instead of guessing APIs. Prefer the language SDK file plus the core NIPs cheat sheet.

## Guides

| File | Contents |
| --- | --- |
| [`nips/core-llms.txt`](nips/core-llms.txt) | Core NIPs cheat sheet |
| [`nips-llms.txt`](nips-llms.txt) | Condensed NIP catalog |
| [`blossom-llms.txt`](blossom-llms.txt) | Blossom BUD-01/02 and NIP-B7 |
| [`contextvm-llms.txt`](contextvm-llms.txt) | ContextVM / Nostr MCP and NIP-90 notes |
| [`typescript/nostr-tools-llms.txt`](typescript/nostr-tools-llms.txt) | nostr-tools 2.27 |
| [`typescript/ndk-llms.txt`](typescript/ndk-llms.txt) | NDK 3.0.3 |
| [`rust/nostr-sdk-llms.txt`](rust/nostr-sdk-llms.txt) | Rust nostr-sdk 0.45 |
| [`python/nostr-sdk-llms.txt`](python/nostr-sdk-llms.txt) | Python nostr-sdk 0.45.2 |
| [`go/nostr-llms.txt`](go/nostr-llms.txt) | fiatjaf.com/nostr |
| [`rust-nostr/js-llms.txt`](rust-nostr/js-llms.txt) | Nostr Dev Kit JS bindings |
| [`rust-nostr/python-llms.txt`](rust-nostr/python-llms.txt) | Nostr Dev Kit Python bindings |
| [`rust-nostr/swift-llms.txt`](rust-nostr/swift-llms.txt) | Nostr Dev Kit Swift bindings |

## Validate locally

```bash
python3 scripts/validate_llms.py
python3 scripts/validate_llms.py --write
```

`--write` regenerates `llms-full.txt`. Run the same check locally; it fails if the index, bundle, or markdown structure drift.

## Protocol sources

Guides are grounded in the [NIPs repository](https://github.com/nostr-protocol/nips), [Blossom BUDs](https://github.com/hzrd149/blossom), [ContextVM docs](https://docs.contextvm.org/), and the current SDK docs for each language.
