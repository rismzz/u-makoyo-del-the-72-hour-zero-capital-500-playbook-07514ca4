"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Standard library only. Deterministic: same text on every run.
"""

import os

TEXT = """72-HOUR $500 PLAYBOOK: $0 upfront, solo dev + AI. Paid via Stripe link on delivery. 4 x $125 = $500.

H0-6 HUNT: pitch 20/day on Upwork, Fiverr, Contra, r/forhire.
1. Upwork: Shopify owner losing sales at checkout. Deliverable: checkout fix in 24h. $125. Send: "Hi, I fix slow Shopify checkouts in 24h, $125, paid on delivery. Free audit?"
2. Fiverr: Etsy seller with weak listing photos. Deliverable: 10 product mockups in 12h. $125. Send: "10 scroll-stopping Etsy mockups, $125, 12h, paid on delivery."
3. Contra: SaaS founder whose trial users never convert. Deliverable: 5-email onboarding sequence, 12h. $125. Send: "Your 5-email trial-to-paid sequence, $125, 12h, paid on delivery."
4. r/forhire: gym owner with no online booking. Deliverable: booking landing page in 18h. $125. Send: "Booking landing page for your gym, $125, 18h, paid on delivery."

H6-66 BUILD in order; deliver, send Stripe link, get paid. H66-72: chase unpaid invoices, offer $125/mo maintenance. $500 banked."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
