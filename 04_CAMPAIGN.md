# 04 — LIVE CAMPAIGN

**Last updated: 2026-09-04**

This is what is actually running in Smartlead right now. When the copy here and
Smartlead disagree, Smartlead is the truth — update this file.

---

## Settings

| | |
|---|---|
| Tool | Smartlead |
| Campaign | Commercial Roofing Survey Campaign 1st |
| Live since | 2026-08-20 (after 14-day warmup) |
| Inboxes | 10 |
| Per-inbox daily cap | 20, permanent |
| New Leads/Day | 50 (reduced from 100 on 2026-08-25) |
| Open tracking | **OFF** |
| Structure | 4 emails, one thread |
| Timing | E2 day 3 · E3 day 7 · E4 day 12 |

**Consequence of open tracking being off:** open rate is unavailable. Reply rate
is the only signal. No copy change can be A/B measured at current volume.

---

## Email 1 — Day 0

```
Subject: flat roof surveys

Hi {{first_name}},

TPO, EPDM, mod-bit or foam — 10+ years old. Does {{company_name}} still
take that kind of commercial flat roof work?

I book roof condition surveys with facility managers at buildings like
that. Maintenance budget, not replacement bids.

You pay per meeting that actually shows up — not per lead.

One roofer per metro.

Worth seeing the criteria?

Dihan
```

**Changed 2026-09-04:** line 1 was `TPO or EPDM, 10+ years old` — too narrow for
foam and mod-bit markets. See `02_WHAT_FAILED.md` Part 3. **Not yet updated in
Smartlead.**

**Do not churn this email further.** It produced two of the three positive
replies.

---

## Email 2 — Day 3, same thread

```
{{first_name}} — one thing I should have said.

These aren't leads. It's a specific facility manager at a specific
building, booked on your calendar for a roof walk.

Most roofers I talk to have been burned buying leads. That's why you only
pay when someone actually shows.

Tell me your metro and I'll send five of the buildings. No charge — just
so you can see they're real.

Dihan
```

**Open issue:** this CTA promises five real buildings. That list does not exist
and has never been sent. Either build it or revert the CTA to `Still worth a
look?` — do not leave a promise standing that cannot be kept same-day.

---

## Email 3 — Day 7, same thread

```
{{first_name}},

Around year 12–15, EPDM starts pulling away at the flashings. Ponding
areas speed it up. Most building owners don't notice until water is
already inside.

That's the window a condition survey opens — before the crisis, before
the budget closes.

Those are the buildings on my list. Want to see the criteria?

Dihan
```

Kirk Mannor replied to this one. Strongest technical proof in the sequence.

**Check in Smartlead:** the source doc once carried a typo `{{first_name}]` with
a closing bracket. Confirm the merge tag is correct or prospects see the raw
tag.

---

## Email 4 — Day 12, same thread, breakup

```
{{first_name}} — closing this out.

If commercial survey meetings aren't something you need right now, that's
a fine answer and I'll stop.

If it's just bad timing, reply "later" and I'll check back in a few
months.

Either way, appreciate you reading.

Dihan
```

---

## Standing gap

**The "criteria" document does not exist.** Email 1 and Email 3 both offer it.
Three prospects have asked for it. It has been hand-typed three times and saved
zero times.

Until it exists as a file, every yes gets an improvised answer of varying
quality, and speed-to-lead — his only structural edge — is spent writing instead
of sending.
