# Employee IT Offboarding Checklist Template

A starter checklist for closing down an employee's IT access and
equipment when they leave — accounts, email, devices, keys, and
handover. It records each step, who owns it, and when it was done, so
nothing is left open after the last day: no live account, no laptop
sitting unreturned, no shared password nobody rotated.

> **Sample / Demo only.** Every person, date, account, and device in
> this repo is placeholder example content. It is a learning template,
> not a real offboarding record. Adapt it with your own process, and
> never put real staff names, usernames, serial numbers, or internal
> system names in it.

## What's inside

| File | What it is |
| --- | --- |
| `employee-it-offboarding-checklist.csv` | Offboarding checklist template (sample rows) |
| `docs/offboarding-guide.md` | How to run an offboarding, step by step |
| `docs/diagram.png` | Sample offboarding timeline diagram (demo) |
| `scripts/offboarding-summary.py` | Starter script: summarise the checklist |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `employee-it-offboarding-checklist.csv` and replace the sample
   rows with your own leavers. Keep the sample rows as a format
   reference or delete them.
2. Read `docs/offboarding-guide.md` and work through the four parts:
   accounts, devices, access, and handover.
3. Run the summary script to see what is still open at a glance:

   ```bash
   python3 scripts/offboarding-summary.py employee-it-offboarding-checklist.csv
   python3 scripts/offboarding-summary.py employee-it-offboarding-checklist.csv --as-of 2026-12-10
   ```

4. Nothing is "done" until every row for a leaver says Done. An
   offboarding that is 90% finished is not finished — the one open
   account is the one that gets used.

## The four parts (in brief)

1. **Accounts** — list every account the person had: email, ERP,
   file shares, VPN, and any shared logins. Disable, then remove.
2. **Devices** — collect every device: laptop, phone, keys, badges,
   and any spares. Record the return, not just the request.
3. **Access** — rotate shared passwords the person knew, remove
   them from groups and mailing lists, and revoke remote access.
4. **Handover** — confirm files and ongoing work are handed over to
   someone named, before the last day, not after.

## License

MIT — see `LICENSE`.
