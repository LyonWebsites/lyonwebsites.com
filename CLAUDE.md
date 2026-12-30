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

## Contact limits and opt-outs (added 2026-12-10 after audit)
- **Max 2 emails per business, ever** (first email + one follow-up), counting Gmail AND Resend.
  The 21 rows with status `max_contacts` in `_tools/prospects.csv` (Dec 8 Gmail batch) already got 2-4
  emails: never cold-email or follow up with them again. Reply only if they write first.
- Before any send, also check status in prospects.csv: skip `opted_out`, `max_contacts`, `bounced`.
- Opt-outs: set status=opted_out, label the Gmail thread "Outreach Replies/Opted out", AND add the
  address to Resend suppression (`add-suppression`) so no session can email it again.
- Only ONE session may send a batch on a given day. Check Resend `list-emails` for today first.

## Website check before calling a lead "no website" (added 2026-12-10)
Audit found 7 of 14 "no website" leads actually had live sites. A Google profile with no website
field is NOT enough. Before status=no website, check ALL of: (1) search "<name>" + city and
"<name>" + phone; (2) the listing's website field on YellowPages, Birdeye, LeadStal, BBB, Angi,
GuildQuality; (3) obvious domains (<name>.com, <name><city>.com, <name><state>.com).
Record what you checked in notes. A dead/expired domain = has_website=expired (good lead, say so).

## Facebook messages
- Facebook DMs are sent by Will by hand from his own Facebook account (no automation; Meta forbids
  it). Claude drafts them in prospects.csv / project files and sets channel=facebook,
  status=fb_message_drafted. Will marks status=fb_messaged after sending.
- Demos for Facebook leads still live at `https://lyonwebsites.com/demo/<slug>/`.

## Pricing source of truth
- Prices in any outreach must match index.html: Starter $399, Business $750, Growth $1,250,
  $0 down at $99/mo (12-month minimum), Care $49/mo, Care Plus $129/mo.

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

## Email source quality (added 2026-12-29 after 5 of 27 bounced)
- Dec 29 batch: 5 of 27 (19%) hard-bounced. 4 of the 5 came from YellowPages listings with no recent reviews
  (plus 1 from the City of OKC vendor list). Emails from the OU food-truck list (FY27) and active OKC vendor-list
  entries delivered fine.
- Don't send to an address whose only source is an old directory listing (YellowPages/Superpages) unless the
  business shows activity within ~12 months (recent reviews, posts, permits). Aim for bounces under 3%.
- After a batch with 2 or more bounces, the next batch should be smaller, not bigger.
