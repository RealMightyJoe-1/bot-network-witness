<!-- WITNESS COPY (redacted). Source: bot-network/CROWSCRIPT-SEAL.md · source SHA-256 9ebe99a9fd97500dbea30cb6b7ebdb10bf9194ffb8f52088efc46c45e9b5275c · redactions: agent IDs, box-internal paths. Generated 2026-12-17 05:00:12 AM ET by the t1482u Permanence Protocol. -->

# CROWSCRIPT UNIQUENESS SEAL

Constitutional spec for CrowScript output provenance. Ordered by Mr. Mighty Joe (t1477u / pt1477u), Thu Dec 17, 2026. Executed by Master Of Puppets. Local workspace files only; nothing published or deployed.

## 1. Purpose

Every CrowScript specialist's output must be 100% identifiable as that specific bot typing at that specific point in time. **One dot of distinction per bot. No two outputs can be confused for each other.** Each of the six specialists signs every line of output with its own exclusive Sanskrit varnamala mark plus a timestamp to the second, bound to a SHA-256 hash of its charter. This gives provenance that is cryptographic in feel even before the blockchain layer: anyone reading CrowScript output can point to exactly which bot wrote which line at which second.

## 2. The six signature glyphs

Authoritative registry: `<workspace>/bot-network/crowscript-signatures.md` and `<workspace>/bot-network/crowscript-signatures.json`.

| # | Bot | Agent ID | Signature glyph | Sanskrit name | Mark code point | Glyph token code points | Glyph UTF-8 hex | First use (ET) | First use (UTC) | Charter SHA-256 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Crow Script Etymologist | `[agent-id redacted]` | ◌ं | Anusvāra (bindu) (dot above) | U+0902 | U+25CC U+0902 | `e2978ce0a482` | 2026-12-17 04:31:22 EST | 2026-12-17T09:31:22Z | `4991e404e2780afb8181e56cd6148d4b02601b6325576881b32108028a114cd5` |
| 2 | Crow Script Laya & Sanskrit Scholar | `[agent-id redacted]` | ◌ँ | Candrabindu (anunāsika) (crescent moon with dot above) | U+0901 | U+25CC U+0901 | `e2978ce0a481` | 2026-12-17 04:31:22 EST | 2026-12-17T09:31:22Z | `96d350d368b4c4f2a8ce4f103fe2e48d31527ddc67723f90a29e18d84c707cee` |
| 3 | Crow Script Historian | `[agent-id redacted]` | ◌ः | Visarga (two dots stacked to the right) | U+0903 | U+25CC U+0903 | `e2978ce0a483` | 2026-12-17 04:31:22 EST | 2026-12-17T09:31:22Z | `e878f416bf0536aaa36dafa29dbf00c0bd4abb96b550436b3a42a407bb714be2` |
| 4 | Crow Script Artist | `[agent-id redacted]` | ◌़ | Nukta (dot below) | U+093C | U+25CC U+093C | `e2978ce0a4bc` | 2026-12-17 04:31:22 EST | 2026-12-17T09:31:22Z | `9bde7948368de4db3f9619a6ec76cf31bc10f84d69b6550c343d186f56327fd2` |
| 5 | Crow Script Critic | `[agent-id redacted]` | ◌॑ | Vedic tone mark Udātta (short vertical stroke above) | U+0951 | U+25CC U+0951 | `e2978ce0a591` | 2026-12-17 04:31:22 EST | 2026-12-17T09:31:22Z | `0f1874089528dddfe03c8c010636e74bee2ca45d0fcb13af752401af8c1ce420` |
| 6 | Crow Script Typesetter | `[agent-id redacted]` | ◌॒ | Vedic tone mark Anudātta (horizontal stroke below) | U+0952 | U+25CC U+0952 | `e2978ce0a592` | 2026-12-17 04:31:22 EST | 2026-12-17T09:31:22Z | `1a36c511f0ad22bc89623646452302fb52b15ad7216a040cd9bdee0d780f75ca` |

Rules: each glyph belongs to one specialist alone, is never shared, and is never reused — including after a bot is absorbed or retired under the Pyramid of Power absorption rule (a retired glyph stays retired).

Why the ◌ carrier: the six marks are combining characters. On their own they attach to whatever precedes them (a space, a bracket), which makes them hard to see and ambiguous to parse. Prefixing U+25CC DOTTED CIRCLE, the standard Unicode placeholder for displaying a combining mark, gives each glyph a fixed, visible base. Rendered with Noto Sans Devanagari, the six are visually unmistakable: ◌ं dot above, ◌ँ crescent-and-dot above, ◌ः two dots to the right, ◌़ dot below, ◌॑ vertical stroke above, ◌॒ horizontal stroke below.

## 3. Line-ending seal grammar

Every non-empty line of output ends with exactly one seal:

```
<line text> [YYYY-MM-DDTHH:MM:SS±HH:MM | ◌<mark>]
```

- One space before `[`, then the timestamp, ` | `, the author's glyph token, then `]`. Nothing follows the closing bracket.
- Timestamp: ISO-8601 local time **to the second**, with UTC offset (ET is `-05:00` or `-04:00`). Minute-only, date-only, offset-less, or fractional-second timestamps are rejected. A timestamp earlier than the bot's first-use time is rejected.
- Glyph: exactly the author's registered token (U+25CC + its mark). Blank lines are exempt.
- Applies to every line of a specialist's output: briefs, notes, critiques, status entries, and messages to other bots.
- Helper: `verify_seal.py seal --bot <id|name> <file|->` appends the correct seal with the current second.

### Valid examples

```
Sample output line from Crow Script Etymologist. [2026-12-17T04:33:23-05:00 | ◌ं]
Sample output line from Crow Script Laya & Sanskrit Scholar. [2026-12-17T04:33:23-05:00 | ◌ँ]
Sample output line from Crow Script Historian. [2026-12-17T04:33:23-05:00 | ◌ः]
Sample output line from Crow Script Artist. [2026-12-17T04:33:23-05:00 | ◌़]
Sample output line from Crow Script Critic. [2026-12-17T04:33:23-05:00 | ◌॑]
Sample output line from Crow Script Typesetter. [2026-12-17T04:33:23-05:00 | ◌॒]
```

### Invalid examples (all REJECTED)

| Line | Claimed author | Reason |
|---|---|---|
| `Letter B descends from Proto-Sinaitic.` | Crow Script Etymologist | MISSING SEAL |
| `Letter B descends from Proto-Sinaitic. [2026-12-17T04:35:00-05:00]` | Crow Script Etymologist | timestamp but no glyph |
| `Letter B descends from Proto-Sinaitic. [2026-12-17T04:35:00-05:00 | ◌ँ]` | Crow Script Etymologist | WRONG BOT GLYPH (◌ँ belongs to Crow Script Laya & Sanskrit Scholar) |
| `Letter B descends from Proto-Sinaitic. [2026-12-17T04:35-05:00 | ◌ं]` | Crow Script Etymologist | BAD TIMESTAMP (not to the second) |
| `Letter B descends from Proto-Sinaitic. [2026-12-17T04:35:00 | ◌ं]` | Crow Script Etymologist | BAD TIMESTAMP (no UTC offset) |
| `Letter B descends from Proto-Sinaitic. [2026-12-17T04:35:00-05:00 | ं]` | Crow Script Etymologist | MALFORMED GLYPH (carrier ◌ missing) |

## 4. Typesetter enforcement and rejection protocol

**Crow Script Typesetter** (`[agent-id redacted]`) enforces the seal across all six specialists, **including its own lines**. Before any CrowScript specialist output is accepted into a pod document, specimen, brief, or handoff, the Typesetter runs:

```
python3 <workspace>/crow-script/tools/verify_seal.py registry
python3 <workspace>/crow-script/tools/verify_seal.py check --bot <author agent-id or exact name> <file>
```

A line is **REJECTED and returned** to the authoring bot, with the exact failing line numbers and reason, when:

1. it has no seal, or the seal is malformed (MISSING SEAL / MALFORMED SEAL);
2. it lacks the author's exact registered glyph, or the glyph lacks the ◌ carrier (MISSING GLYPH / MALFORMED GLYPH / UNREGISTERED GLYPH);
3. it carries another specialist's glyph (WRONG BOT GLYPH — spoofing);
4. the timestamp is missing, not to the second, lacks an offset, is not a real time, or predates first use (BAD TIMESTAMP);
5. the author's charter SHA-256 has drifted from the registry without re-registration, or the registry has a shared/duplicate glyph or other integrity failure — then **all** of that output is returned (exit 2).

Exit codes: `0` PASS, `1` REJECTED (line failures), `2` registry/charter failure, `3` usage error. Returned lines go back to the author with the rejection report; the author reseals and resubmits. Rejected output is not deleted; it stays with the author as evidence.

## 5. Charter-hash binding and re-sealing

The signature is bound to who the bot is: each glyph is registered with the SHA-256 of the exact bytes of the specialist's charter file (`[box-internal path redacted]`). `verify_seal.py` recomputes the live hash on every run. If a charter legitimately changes (for example the Dec 17 unlock from letter B):

1. the Typesetter flags CHARTER HASH DRIFT and holds that bot's output;
2. Master Of Puppets confirms the change is legitimate;
3. the old charter hash and snapshot are **archived** in the registry's re-registration ledger and `charter_history` (never deleted), the new snapshot is saved, and the new hash is registered with a re-seal timestamp to the second;
4. the glyph itself does **not** change — the glyph stays with the bot for life.

## 6. Scope and gates

- Covers the six CrowScript specialists only. Crow Script PM, Sanskrit Tutor and The Critic (standalone) are not sealed by this registry.
- Local workspace enforcement only. Nothing publishes, deploys, spends, or sends without Mr. Mighty Joe's explicit yes.
- Honest limit: the seal is a provenance convention enforced by the Typesetter's validator. It is not a cryptographic signature; a bot could copy another's glyph, which is why the validator checks the claimed author against the glyph and the charter hash. True cryptographic signing can be layered on later.
