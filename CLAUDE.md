# Lyon Websites — rules for every Claude session and scheduled task

## Sending outreach email (read before sending ANY email to a business)
- **Never send prospect emails through the Gmail connector.** It rewrites every link
  (even plain-text "lyonwebsites.com") into a `google.com/url?q=...` redirect, so
  recipients hit a Google "Redirect Notice" page instead of the demo/site. Verified 2026-12-09.
- Send all outreach through the **Resend** connector only:
  - from: `William at Lyon Websites <william@lyonwebsites.com>`
  - replyTo: `lyonwebsites4you@gmail.com`
  - Click/open tracking is OFF on the domain; keep it off (tracking also rewrites links).
  - Every email: working `https://lyonwebsites.com/demo/<slug>/` link (and plain-text copy),
    phone (405) 540-6408, footer "Don't want emails like this? Just reply "no thanks" and I won't contact you again."
    + "Lyon Websites · 3540 NW 56th St, Unit 205, Oklahoma City, OK 73112",
    and header `List-Unsubscribe: <mailto:lyonwebsites4you@gmail.com?subject=unsubscribe>`.
- If the Resend connector is not available in your session, **do not send outreach at all**;
  build demos / research only and report that sending was skipped.
- Replies to Resend emails land in the Gmail inbox as new threads with subjects like
  "Re: A free demo website for <Business>". Replying to a prospect: use Resend too (links!).

## Daily volume (owner's ramp, shared across ALL sessions)
- Dec 9–11, 2026: max 20 new businesses/day. Dec 12–15: max 40/day.
  From Dec 16: may add +10/day per day only if Resend shows bounces < 3% and no spam
  complaints; hard cap 90/day (Resend free plan: 100/day, 3000/month incl. replies).
- Count today's sends with Resend `list-emails` (not Gmail Sent — Resend mail isn't in Gmail Sent).

## Before sending (mandatory QA)
1. Dedupe against `_tools/prospects.csv` AND Resend `list-emails` AND Gmail labels
   "Outreach/Do Not Email" / "Outreach Replies/Opted out". Never email an opted-out business.
2. Push demos to main, wait for the "pages build and deployment" Actions run to succeed.
3. Run an independent QA subagent over the batch (links exact, demo slug exists, names/phones match,
   no invented facts, no stars on ratings under 5.0, pricing matches index.html). Fix every blocker first.
4. Log each business in `_tools/prospects.csv` (status=emailed, notes include "via Resend").

## Demos
- Generator: `python3 _tools/demo.py _tools/demos/<slug>.json demo/<slug>`.
  Optional keys: `visit_title` (e.g. "Service area"), `nostars` (true for ratings below 5.0).
  Directions/Maps buttons auto-hide when the address has no street number.
