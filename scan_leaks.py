#!/usr/bin/env python3
"""Strict leak scanner for the public witness repo. Exit 0 only when 0 leaks."""
import os, re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
ALLOW_EMAILS = {"master-of-puppets@realmightyjoeproductions.com"}  # signing principal, required for signature checks
PATTERNS = {
  "uuid": r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
  "github_token": r"(ghp_|gho_|ghu_|ghs_|ghr_|github_pat_)[A-Za-z0-9_]{10,}",
  "openai_style_key": r"\bsk-[A-Za-z0-9_-]{16,}",
  "slack_token": r"xox[abprs]-[A-Za-z0-9-]{10,}",
  "aws_key": r"AKIA[0-9A-Z]{16}",
  "private_key_block": r"-----BEGIN [A-Z ]*PRIVATE KEY-----|OPENSSH PRIVATE KEY",
  "secret_assignment": r"(?i)\b[A-Z0-9_]*(SECRET|TOKEN|PASSWORD|API_KEY)[A-Z0-9_]*\s*[=:]\s*\S{6,}",
  "routine_webhook_secret": r"ROUTINE_WEBHOOK_SECRET",
  "box_path": r"/home/box/",
  "store_path": r"/cursor/stores/",
  "store_id": r"store-[0-9a-f]{8}",
  "workspace_abs_path": r"(?<![<\w])/workspace/",
  "phone": r"(?<![\w.])\(?\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}(?!\w)",
  "card_like": r"\b(?:\d[ -]?){13,16}\b",
}
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
leaks = []; files = 0
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d != ".git"]
    for f in fn:
        p = os.path.join(dp, f); files += 1
        try: text = open(p, encoding="utf-8").read()
        except Exception: leaks.append((p, "binary/unreadable file")); continue
        if f == os.path.basename(__file__): continue
        for name, pat in PATTERNS.items():
            for m in re.finditer(pat, text):
                if name == "card_like" and re.fullmatch(r"[\d]+", m.group().replace(" ", "")) and len(m.group().strip()) < 13: continue
                leaks.append((os.path.relpath(p, ROOT), f"{name}: {m.group()[:40]}"))
        for m in EMAIL.finditer(text):
            if m.group() not in ALLOW_EMAILS:
                leaks.append((os.path.relpath(p, ROOT), f"email: {m.group()}"))
for p, why in leaks: print(f"LEAK {p}: {why}")
print(f"scanned {files} files, {len(leaks)} leaks")
sys.exit(1 if leaks else 0)
