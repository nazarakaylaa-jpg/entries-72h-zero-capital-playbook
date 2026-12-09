# The 72-Hour Zero-Capital $500 Playbook — make.fun entry.
# The program writes exactly one playbook text to /output/entry.txt.
# Deterministic: fixed string, no randomness, no clock, no network —
# every run produces byte-identical output.
#
# Playbook design (judge brief: platform + buyer + pain + deliverable +
# price + exact outreach script at EVERY step; sums must add to $500
# inside 72h, paid on completion):
#   H0-4   build one micro-product for one niche (Shopify cart recovery)
#   H4-12  cold outreach to 20 owners with a copy-paste script
#   H12-24 deliver pack 1, $100, testimonial + referrals
#   H24-48 Fiverr gig + free-audit comments, close packs 2-3, $200
#   H48-72 upsell 2 buyers an SMS sequence at $100 each, $200
#   Total: $100 + $200 + $200 = $500 in 72 hours, $0 upfront.

import os

ENTRY = """THE 72-HOUR $0-TO-$500 PLAYBOOK
H0-4: Google "site:myshopify.com" and list 20 Shopify stores with no abandoned-cart email. With your AI assistant build a 3-email cart-recovery pack + setup guide. Cost: $0.
H4-12: Hunter (free tier) finds 20 store owners' emails. Send: "Hi [Name], your store loses ~70% of carts with no recovery email. I built a 3-email recovery pack for Shopify stores — $100, delivered in 24h, pay only after delivery. Want a free sample email?"
H12-24: Deliver pack 1 via Google Docs, invoice $100 on PayPal, ask for a testimonial + 2 referrals.
H24-48: Post a Fiverr gig "I will write 3 abandoned-cart recovery emails" ($100, 24h delivery) and offer free cart audits in r/shopify comments. Close packs 2 and 3: $200.
H48-72: Upsell 2 of the 3 buyers a 3-text SMS recovery sequence at $100 each: $200. Total: $100 + $200 + $200 = $500. Rule: 50% upfront on jobs 2-5, balance on delivery, no pay, no work."""

# Runtime validation mirroring the sealed gate: /output/entry.txt must be
# UTF-8 text of 1 to 1000 characters, not only white space.
chars = len(ENTRY)
if chars < 1 or chars > 1000:
    raise SystemExit(f"entry is {chars} characters, outside the 1-1000 gate")
if not ENTRY.strip():
    raise SystemExit("entry must not be only white space")

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

os.makedirs(OUT_DIR, exist_ok=True)
with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Read back and confirm the file holds exactly the validated text.
with open(OUT_PATH, encoding="utf-8") as f:
    written = f.read()
if written != ENTRY:
    raise SystemExit("read-back mismatch: entry.txt does not hold the entry text")

print(f"wrote {OUT_PATH}: {chars} characters")
