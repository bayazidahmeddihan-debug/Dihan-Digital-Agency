# 00 — LIVE NUMBERS

**Last updated: 2026-09-04**
**Update this file every Friday. Anything older than 7 days is stale and
OPERATOR should say so before using it.**

---

## The only scoreboard

| | Target | Actual | Gap |
|---|---|---|---|
| Paying clients | 3 | **0** | 3 |
| Cash collected | $3,000 | **$0** | $3,000 |
| Days since campaign went live | — | 15 | — |

Campaign start: 2026-08-20 (after 14-day warmup).

---

## Sending infrastructure

| Item | Value |
|---|---|
| Tool | Smartlead |
| Inboxes | 10 |
| Per-inbox daily cap | 20 (permanent) |
| Theoretical daily max | 200 |
| New Leads/Day setting | 50 (reduced from 100 on 2026-08-25) |
| Campaign name | Commercial Roofing Survey Campaign 1st |
| Sequence | 4 emails, same thread, E2 day 3 / E3 day 7 / E4 day 12 |
| Open tracking | OFF |

---

## Campaign results to date

| Metric | Value | Confidence |
|---|---|---|
| Prospects reached | ~550 | Dihan's count, 2026-09-04 |
| Total replies | **[NEEDS INPUT]** | pull from Smartlead |
| Positive replies | 3 | verified — see `05_DEALS.md` |
| Positive reply rate | ~0.5% | derived from 3/550 |
| Bounce rate | **[NEEDS INPUT]** | pull from Smartlead |
| Meetings booked | 0 | |
| Proposals / Looms sent | **[NEEDS INPUT]** | |
| Unsubscribes / removal requests | 2 | verified 2026-09-08 |
| Confirmed dead businesses | 1 | verified 2026-09-08 |

**Note on reply counting:** strip out-of-office and bot replies before
recording Replied and Positive. Still mine them for named alternate contacts.

---

## Reply log

Every reply, dated. This is how a trend gets spotted before it becomes a
problem.

| Date | Type | Who | Outcome |
|---|---|---|---|
| 2026-08-21 | Positive | Alan Castle, RoofTech (UK) | Cold, 18 days silent |
| 2026-08-31 | Positive | Kirk Mannor, American Roofing (Phoenix) | Stalled on structure |
| 2026-09-03 | Positive | Johnny Lawrence, Titan Roofing (AZ) | Live, follow-up sent |
| 2026-09-07 | "Later" | Michael, Apex Denver Roofing | Parked — re-contact October |
| 2026-09-08 | Unsubscribe | — | Removed, blocklisted |
| 2026-09-08 | Closed business | — | Removed, blocklisted |

**Observed so far:** the breakup email (E4) is producing replies. Do not remove
it from the sequence.

**Suppression rule:** an opt-out is permanent and applies to every future
campaign, not just this one. Removal happens in three places — Smartlead global
block list, the master CSVs, and a standing suppression file. Removing from the
campaign alone means they return on the next import.

---

## Lead inventory

| Source | Companies | Have website | Have decision-maker name |
|---|---|---|---|
| JM Peak Advantage (US commercial certified) | 1,730 | 552 | **0** |
| — of which had no website originally | 1,062 | 328 found 2026-09-04 | 0 |

**Bottleneck:** zero decision-maker names across the entire 1,730. Every send
currently goes to a generic or inferred contact.

---

## Money

| Item | Value |
|---|---|
| Monthly tool ceiling | ~$150 |
| Current monthly spend | **[NEEDS INPUT]** |
| Cash on hand | **[NEEDS INPUT]** |
| Recurring income | **[NEEDS INPUT]** — confirm whether the legacy client still pays |

---

## Weekly targets (standing, until changed)

| Metric | Target |
|---|---|
| Emails sent | 1,500/wk |
| New verified leads | 500/wk |
| Reply rate | 1.5–4% |
| Positive replies | 8+/wk |
| Proposals sent | 3+/wk |
| Bounce rate | under 2% |
| Days with zero sends | 0 |

**Reality check:** at 200/day theoretical max, 1,500/wk needs ~7.5 full sending
days. The 1,500 target is not reachable on current infrastructure. Either the
target or the inbox count has to move — flag this rather than pretending both
hold.
