# Strings Attached — Permanence Witness (public, read-only, redacted)

This repository is the outside witness for the REALMIGHTYJOE PRODUCTIONS bot network ("Strings Attached",
Pyramid of Power). It holds only sealed, redacted copies of the constitution layer, so anyone can
check its hashes and signatures without trusting the bot network.

Contents:
- `PYRAMID.md`: redacted Pyramid of Power constitution (tiers, roles, the 100% approval gate, doctrines)
- `CROWSCRIPT-SEAL.md`: redacted CrowScript Uniqueness Seal spec (six varnamala glyphs, format, verification rules)
- `ABSORPTION-LEDGER-INDEX.md`: absorption index with dates, role names, outcomes and artifact hashes
- `INTEGRITY-MANIFEST.md`: SHA-256 commitments to the private source files
- `PERMANENCE.md`: the permanence manifest (signing key, remotes, recovery status)
- `SHA256SUMS`: hashes of every file in this repo
- `keys/`: the public SSH signing key and the `allowed_signers` file. **Public key only, no private key.**

Redactions: private agent IDs (UUIDs) are replaced with `[agent-id redacted]`, and box-internal paths are
replaced with `[box-internal path redacted]`. Each redacted document's first line records the SHA-256 of
its private source file.

## Verify it yourself

```bash
git clone https://github.com/RealMightyJoe-1/bot-network-witness.git && cd bot-network-witness
sha256sum -c SHA256SUMS                     # every file matches its published hash
git config gpg.ssh.allowedSignersFile keys/allowed_signers
git log --show-signature                    # every commit: Good "git" signature
git verify-commit HEAD
ssh-keygen -lf keys/rmj_permanence_signing_ed25519.pub
# expected: SHA256:KazbGU/hEQ8O2zGoVoELoAy75mxB3bsDzpYSq3mLgg8 (ED25519)
```

## Detached signature (works on GitHub copies too)

The GitHub copy is uploaded through the GitHub API, so GitHub creates those commits itself. The
Ed25519-signed git history lives in the private permanence mirror. To check the GitHub copy
cryptographically, verify the detached SSH signature over SHA256SUMS:

```bash
sha256sum -c SHA256SUMS
ssh-keygen -Y verify -f keys/allowed_signers -I master-of-puppets@realmightyjoeproductions.com -n git -s SHA256SUMS.sig < SHA256SUMS
# expect: Good "git" signature for master-of-puppets@realmightyjoeproductions.com with ED25519 key SHA256:KazbGU/hEQ8O2zGoVoELoAy75mxB3bsDzpYSq3mLgg8
```

If someone later shows you a private source file (for example PYRAMID.md), run `sha256sum` on it and
compare the result with `INTEGRITY-MANIFEST.md` or the source hash in the redacted copy's header.

No secrets, credentials, private keys or private agent IDs are in this repository. An automated scan
checks every commit for them.
