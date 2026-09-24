# 02 — WHAT FAILED & WHAT IS SETTLED

**Last updated: 2026-09-04**

Read this before recommending anything and before researching anything. When a
question is answered here, build on the answer instead of re-opening it.

Findings here can be revised by new evidence — when you revise one, say so and
date it.

---

# PART 1 — OFFERS THAT PROVED UNDELIVERABLE

## Missed-Call-Text-Back (killed, 2026-05)

Requires A2P 10DLC registration: a US EIN plus a TCR Reseller ID. Dihan has
neither. Since 2025 carriers block 100% of unregistered traffic.

**Settled ruling:** any offer requiring US carrier messaging registration is
outside what he can deliver. This includes bulk or automated SMS of any kind.

**Not covered by this ruling:** manual person-to-person texting from a personal
number (e.g. Google Voice) to someone who has already replied to him. That is a
different regulatory category and remains open.

## Google Local Services Ads (killed, 2026-05)

Requires the *client's* license, insurance, and an Evident background check.
Dihan cannot perform any of it on their behalf.

**Settled ruling:** cannot be his service. Could only ever be a client-side
task he coaches.

---

# PART 2 — EXECUTION MISTAKES ALREADY PAID FOR

| Mistake | Cost | Correction |
|---|---|---|
| Measuring deliverability with mail-tester | Believed inbox placement was fine when 75% was landing in spam | mail-tester scores content, not placement. Use GlockApps for placement |
| Guessing emails by permutation | Bounces and spam-trap hits | Verify. Reoon survival on registry domains ≈ business_domain_count × 0.33; freemail survives ≈ 0% |
| Stopping at ~1,000–1,500 lifetime sends | Every conclusion about niche and copy was statistically meaningless | Benchmark is ~10,000 sends to first client |
| Changing niche + offer + delivery + tooling at once | Every result uninterpretable, every restart cost 4–6 weeks | One variable at a time |
| Client paying $500/mo while Dihan collected $0 | Jan 2026 | Never deliver before payment clears |
| Deduping on one layer | Duplicate sends | Dedupe on three: email, domain, normalized company name. Smartlead export is ground truth, not disk CSVs |

**History:** Jan 2026 — ~80 emails, 1 client closed, relationship died on
delivery. Apr–May 2026 — ~500 leads, 30–50/day, 4 replies, then discovered 75%
spam placement, paused. Jun–Jul 2026 — full stall, zero outreach.

**Mike Bertoli / New Vision Construction:** chapter closed 2026-07-31. Not
reopened, not discussed unless he raises it.

---

# PART 3 — SETTLED RESEARCH (do not re-run these)

## Cold email copy

**"TPO or EPDM" was too narrow (settled 2026-09-04).**
Arizona, New Mexico and Nevada commercial low-slope roofs run on SPF foam,
mod-bit and tile, not single-ply. Johnny Lawrence (Titan Roofing, AZ) replied
"we do not do TPO or have EPDM here" despite being a genuine commercial
flat-roof contractor.

Exposure measured against the 1,730-company list: AZ 17 + NM 11 + NV 11 = **39
companies, 2.3%**. Texas (158) and Florida (118) use TPO commonly and were never
affected.

**Correction applied:** Email 1 line 1 now reads
`TPO, EPDM, mod-bit or foam — 10+ years old.`
A four-term list works as a checklist where the roofer needs to match only one.
Insider credibility comes from the vocabulary ("mod-bit" is trade shorthand no
marketer writes), not from narrowness.

**Rejected alternative:** splitting into a separate Southwest campaign. Adds
two-campaign overhead and mis-assignment risk to fix 2.3%.

**Do not churn Email 1 further.** It produced two of three positive replies.
Below 2,000 sends with open tracking off, no copy change can be measured.

## Lead data

- **JM Peak Advantage `segments` column is useless** — reads "Roofing" for 1,727
  of 1,730 rows. No roof-system data exists in the source.
- **Zero decision-maker names** across all 1,730 companies. Requires Apollo,
  LinkedIn, or site scraping to fill.
- **328 websites recovered** for the 1,062 that had none (239 HIGH confidence,
  phone-verified). ~734 still without.
- **Directory sites block automated fetching** — BBB, Yelp, YellowPages return
  403; DuckDuckGo HTML returns CAPTCHA. Manufacturer directories with open JSON
  remain the best source.

## The JM directory contains dead businesses (settled 2026-09-08)

A prospect replied: "We closed our roofing company. Please remove me from your
list."

JM Peak Advantage is a **manufacturer certification directory**. A contractor
who certified years ago stays listed after closing. The data carries no
freshness guarantee and no last-verified date.

**What this means for reading his metrics:** some portion of the 1,730 are dead
businesses. Part of the bounce rate is dead domains rather than bad data
hygiene, and part of the silence is nobody being there rather than rejection.
**His true reply rate against reachable businesses is better than the raw
number shows.**

One confirmed case does not size the problem. Do not apply a correction factor
to the reply rate — just stop treating the raw denominator as if every row is a
living company, and flag it when he draws conclusions from the rate.

**Open question worth answering cheaply:** what share of the 1,730 are still
trading? A sample of 50 checked against Google Maps or Secretary of State
records would size it in under an hour.

## Tooling limits

- **WebSearch budget is 200 per session and is shared across every subagent,
  including remote-isolation agents** (discovered 2026-09-04). Parallel agents
  do not each get a fresh budget — the first few consume it and the rest get
  zero. Batch work must be serialized or split across sessions.

---

# PART 4 — THE CURRENT DIAGNOSIS

Three positive replies, zero closes. The failure is entirely post-reply.

| Named failure | Evidence |
|---|---|
| Messages end with optional questions, not steps being taken | Johnny got "Would that be useful?" and went quiet |
| Price quoted before any building was shown | Johnny and Kirk both saw $350 with no picture of what it buys |
| Reply length not mirrored | 2-line reply answered with ~15 lines |
| No follow-up ladder when a thread goes quiet | Alan silent 14 days with no plan |
| The promised "criteria" document does not exist | Promised in Email 1 and Email 3; asked for three times; improvised three times |

**Highest-leverage unbuilt asset:** the criteria one-pager, plus a sample list
of 4–5 real buildings to send before quoting price.

---

# PART 5 — HOW TO ADD TO THIS FILE

When a real result settles a question, append it with the date and the number
that proved it. Findings from his own campaign outrank any framework or
transcript in this project.
