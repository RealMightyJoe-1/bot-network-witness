# PERMANENCE MANIFEST — public witness copy

Directive: t1482u Permanence Protocol (Thu Dec 17, 2026, America/New_York). Infrastructure only:
no deploys, no spends, no minting.

## Signing key (SSH, Ed25519)
- Fingerprint: `SHA256:KazbGU/hEQ8O2zGoVoELoAy75mxB3bsDzpYSq3mLgg8`
- Public key: `ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIAYj2pD3XQuQ97Lm+7i7JhV4gi+FDNgKKn7pw+foY7kE rmj-permanence-signing-2026-12-17`
- Signer principal: `master-of-puppets@realmightyjoeproductions.com` (a role identity for signing only)
- Every commit from 2026-12-17 onward in the private repos and in this witness is signed with this key.

## Private repos (kept private; not published)
| Repo | Remotes | Initial signed snapshot (identical on both remotes) |
|---|---|---|
| bot-network | origin (primary) + backup, two separate bare repos on persistent private storage | `efef30c0b3a4dac147d237595fd07dccab387da4` |
| crow-script | origin (primary) + backup | `12c464bb8820ab2937b968fe737600a472527329` |
| askaliceatlas-staged | origin (primary) + backup | `ccb52ab1a353532a5546cde01dab646f6ebf2449` |

Later signed commits (including the one that records this manifest) are listed in the private PERMANENCE.md.

## Integrity
See `INTEGRITY-MANIFEST.md` for SHA-256 commitments to 28 critical private files.

## Approval gate
Per the 100% Approval Gate (t1478u), publishing this witness to a public host needs Mr. Mighty Joe's explicit yes.
