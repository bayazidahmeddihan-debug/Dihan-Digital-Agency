# ০১ — ডায়াগনোসিস ও স্ট্র্যাটেজি
*Dihan Digital — Rebuild Plan | তারিখ: ৩১ জুলাই ২০২৬*

---

## অংশ ১: আসল সমস্যাটা কী (কঠিন সত্য)

তুমি ভাবছো তোমার সমস্যা **ক্লায়েন্ট পাওয়া**। সেটা না। তোমার নিজের ডেটা দেখো:

| কী হয়েছিল | কী প্রমাণ করে |
|---|---|
| জানুয়ারি: ১০০ ম্যানুয়াল আউটরিচ → ১ ক্লায়েন্ট ক্লোজ | **তুমি ক্লায়েন্ট পেতে পারো।** ১% close rate কোল্ড আউটরিচে ভালো। |
| কিন্তু "তারপর ক্লায়েন্টের কাজ করতে পারিনি" | ⚠️ **এটাই আসল সমস্যা।** তোমার কোনো deliverable offer ছিল না। |
| এপ্রিল: টুলস কিনলে, ১ মাস ওয়ার্মআপ, ১ মাস সেন্ডিং → ৭৫% স্প্যাম | Infrastructure এর ভুল, effort এর ভুল না। ঠিক করা যায়। |
| ২ মাস স্টাক | ৪-৮ সপ্তাহ পর কোনো ফল না পেলে তুমি থেমে যাও। এটা প্যাটার্ন। |

### তিনটা root cause

**১. Fulfillment gap (সবচেয়ে বড়)**
তুমি এমন জিনিস বিক্রি করেছিলে যা তুমি ডেলিভার করতে পারো না। এটা আবার হলে তুমি শুধু টাকা না, রেপুটেশনও হারাবে। **নিয়ম: যা তুমি নিজের জন্য করতে পারো না, তা বিক্রি করবে না।**

**২. Infrastructure ignorance**
৭৫% স্প্যাম মানে তুমি এমন কিছু করেছিলে যা ২০২৬-এর ফিল্টার সহ্য করে না (নিচে পুরো ডায়াগনোসিস)। এটা তোমার দোষ না — কিন্তু এটা শেখা বাধ্যতামূলক, কারণ **এটাই তোমার প্রোডাক্ট**।

**৩. Feedback loop অনেক লম্বা**
কোল্ড ইমেইল = ১ মাস ওয়ার্মআপ + ১ মাস সেন্ডিং = ৬০ দিন পর প্রথম সিগন্যাল। তোমার মোটিভেশন ৬০ দিন টেকে না। তাই **দ্রুত ফিডব্যাক দেয় এমন একটা প্যারালাল চ্যানেল** লাগবেই।

---

## অংশ ২: নিশ

> 🔴 **সংশোধনী (৩১ জুলাই ২০২৬):** আমি বলেছিলাম "commercial roofing-এ ৯০ দিন লক করো।" **সেটাও ভুল ছিল।**
>
> Fazio: *"The niche is **B2B companies. That's it.** You don't need to niche down beyond that till you have enough results to know what you personally are good at."* এবং *"With cold outreach, **pick 10 to 20 different niches.**"*
>
> কারণটা যুক্তিসঙ্গত: performance pricing-এর পুরো শক্তিই হলো **অনেক ক্লায়েন্ট batch load করা** এবং দেখা কার জন্য ফল আসে। সরু নিশ = কম শট = ধীর শেখা।

### ⚠️ আরো বড় কথা: roofing ক্লায়েন্টদের জন্য ফল আনা কঠিন

Fazio-র ক্লায়েন্ট বাছাইয়ের শর্ত: *"They need to already be successful and have a good offer"* এবং *"If a client has never sold to cold traffic before, the probability that it works is very low **because they don't have a proven front-end cold traffic offer for themselves**."*

**Commercial roofer-রা relationship, referral আর bid দিয়ে বিক্রি করে। তাদের নিজেদের কোনো proven cold traffic offer নেই।** তাই তুমি তাদের meeting এনে দিলেও সেটা ডিলে রূপান্তরিত না-ও হতে পারে — এবং performance model-এ তখন তুমিই ক্ষতিগ্রস্ত।

### 🟢 দ্বিতীয় সংশোধনী — roofing আবার উপরে

> **আমি দুইবার ভুল করেছি: প্রথমে "roofing-এ লক করো" (খুব সরু), তারপর "roofing নামিয়ে দাও" (খুব দূরে)।**
>
> Fazio হুবহু: *"Here are some industries that consistently work well for cold email lead gen: **Finance, B2B SaaS, commercial roofing** for some reason. These are doing very well right now."*
>
> তার যুক্তি: *"businesses that can work with **tens of thousands of different businesses within a large geographic area** — high ticket services where the leads are valuable and deal sizes are large."*
>
> **তোমার মূল প্রবৃত্তি ঠিক ছিল।** roofing রিসার্চ নষ্ট হয়নি।

### ⚠️ আর তিনি আমার সুপারিশ করা দুটো নিশ সরাসরি বাতিল করেছেন

**❌ Recruiting / Staffing** — *"Recruiters are desperate right now, their whole industry is down. That's why they're so interested. But when you sign them, it's really hard to get results **because they can't get results for themselves.**"*

**❌ Commercial cleaning** — *"Cleaning companies respond very well to outreach. **But once you sign them it's a nightmare.** Race to the bottom on price, thin margins, small deals."*

### 🔑 নিশ যাচাইয়ের দুটো অক্ষ

```
অক্ষ ১ — তারা কি সাড়া দেবে?           (marketing)
অক্ষ ২ — সাইন করার পর ফল আনতে পারব?   (fulfillment)
```
> *"**High response rate does not mean good niche.** Most people only think about number one."*
> ⚠️ উচ্চ সাড়া প্রায়ই মরিয়া হওয়ার লক্ষণ — আর মরিয়া মানেই ফল আনা অসম্ভব।

### 🎯 আকারের ব্যান্ড — সবচেয়ে গুরুত্বপূর্ণ ফিল্টার

> **"বড় কোম্পানিতে অনেক decision maker, তারা মিটিং চাইবে, owner কি ইমেইল পড়বে?"** — প্রশ্নটা ঠিক। সমাধান নিশ বদলানো না, **আকার ছোট করা।**

```
✅ ১০–৫০ কর্মী        ← মিষ্টি জায়গা
   · Owner নিজের ইমেইল নিজে পড়ে (কোনো EA নেই)
   · একজনই সিদ্ধান্ত নেয়
   · $350/mo তার নিজের কার্ডের সিদ্ধান্ত — কমিটির না
   · $30k–500k ডিল, তাই $300/meeting তুচ্ছ

⚠️ ৫০–৭৫ কর্মী        সীমারেখা — marketing manager আসতে শুরু করে
❌ ৭৫+ কর্মী          বাদ — procurement, gatekeeper, কমিটি
```

**মনে রাখো: কমিটির সমস্যা $5,000/mo রিটেইনারে আসে, $350/mo-তে না।** ২৫ জনের roofing কোম্পানির মালিক $350 নিজেই ঠিক করে — তার জন্য মিটিং লাগে না। পূর্ণ যুক্তি ও লিড সংগ্রহের সিস্টেম [11-LEAD-ENGINE.md](11-LEAD-ENGINE.md)-এ।

### ✅ চূড়ান্ত নিশ তালিকা

```
🥇 তার নাম-ধরা তালিকা
   · Commercial roofing
   · Finance (B2B — শত শত সাব-নিশ)
   · B2B SaaS

🥈 একই যুক্তি মানে (বড় geo TAM + high ticket + valuable leads)
   · Commercial HVAC / mechanical
   · Restoration (water/fire, commercial)
   · Commercial paving
   · Managed IT / MSP
   · $15k+ LTV আছে এমন B2B consultants

❌ কখনো না
   · Recruiting / staffing
   · Commercial cleaning
```

**নিশ একটা variable, offer একটা constant।** Offer ৯০ দিন লক। নিশ প্রতি ২ সপ্তাহে ডেটা দেখে সাজাও।

<details>
<summary>📁 পুরনো roofing-কেন্দ্রিক বিশ্লেষণ (রেফারেন্সের জন্য রাখা)</summary>

### তোমার প্ল্যানে যে ভুলটা ছিল

**Residential roofing** এ কোল্ড ইমেইল কাজ করে না, কারণ:

1. **Roofers ইমেইলে থাকে না।** তারা ছাদের উপর থাকে, ফোনে কথা বলে। ইনবক্স দিনে একবার খোলে।
2. **সব বিগিনার এজেন্সি roofers কে টার্গেট করে।** তাদের ইনবক্সে দিনে ২০-৪০টা "I can get you more roofing leads" ইমেইল যায়। তুমি noise।
3. **Residential roofing lead gen = Facebook/Google Ads।** এতে ad budget, pixel, landing page, আর অবশ্যই ফোন কল লাগে। তোমার বাজেট নেই, ইংরেজি কলে দুর্বলতা আছে। **Mismatch.**
4. তুমি যে সার্ভিস বিক্রি করবে (ads) আর যে স্কিল তুমি বানাচ্ছো (cold email) — **দুইটা আলাদা**। তাই তোমার নিজের সাফল্য কখনো proof হবে না।

### সমাধান: **Commercial Roofing & Commercial Exterior Contractors, US**

এরা **B2B** বিক্রি করে — property managers, facility managers, REITs, school districts, HOA boards, industrial plants কে।

| কেন এটা তোমার জন্য perfect |
|---|
| ✅ **Deal size $30k–$500k+** → $1,500–3,000/mo রিটেইনার তাদের কাছে কিছুই না |
| ✅ **তাদের বায়ার (property manager) ইমেইলে বাস করে** → কোল্ড ইমেইল আসলেই কাজ করে |
| ✅ **তুমি যেটা নিজের জন্য করছো, ঠিক সেটাই বিক্রি করছো** → তোমার নিজের রেজাল্টই case study |
| ✅ **এই স্পেসে এজেন্সি কম্পিটিশন অনেক কম** (সবাই residential এ ভিড় করে) |
| ✅ **তোমার আগের roofing রিসার্চ নষ্ট হচ্ছে না** |
| ✅ **Seasonality কম** — commercial roofing সারা বছর চলে, storm-dependent না |

### Self-demonstrating pitch (এটাই তোমার সুপারপাওয়ার)

> "This email is the product. I found you, researched you, and reached you cold — with zero ad spend.
> I do the exact same thing to put your name in front of property managers and facility directors in [city].
> Want to see the exact system?"

এই একটা লাইন তোমার সব credibility problem সলভ করে। তোমার কোনো case study লাগে না — **ইমেইলটাই case study**।

### Backup নিশ (যদি ৬ সপ্তাহে roofing এ সাড়া না মেলে)

একই মেশিন, শুধু list বদলাও — এরা সবাই property manager/facility manager কে B2B বিক্রি করে:

1. **Commercial cleaning / janitorial** (recurring contract, খুবই email-friendly)
2. **Restoration companies** (water/fire damage — commercial accounts)
3. **Commercial HVAC / mechanical contractors**
4. **Parking lot paving & striping**
5. **Landscaping & snow removal (commercial)**

</details>

> 💡 উপরের **self-demonstrating pitch**-টা নিশ বদলালেও কাজ করে — শুধু "property managers"-এর জায়গায় ক্লায়েন্টের নিজের বায়ার বসাও। এটা তোমার সবচেয়ে ভালো cold email angle।

---

## অংশ ৩: অফার — কী বিক্রি করবে

### সার্ভিস: **B2B Appointment Setting via Cold Email**

তুমি ক্লায়েন্টের হয়ে property managers/facility directors দের কাছে কোল্ড ইমেইল পাঠাবে এবং **booked appointments** ডেলিভার করবে।

**কেন এই অফার তোমার জন্য:**
- তুমি এটা ১০০% AI + নিজে ডেলিভার করতে পারো (কোনো টিম লাগে না)
- ডেলিভারিতে কোনো ফোন কল লাগে না
- রেজাল্ট মাপা যায় (appointments = হ্যাঁ/না)
- প্রতিটা ক্লায়েন্ট থেকে যা শিখবে, তা তোমার নিজের আউটরিচকেও ভালো করবে (compounding)

### প্রাইসিং — Fazio-র হুবহু কাঠামো

> 🔴 **সংশোধনী (৩১ জুলাই ২০২৬):** এই সেকশনে আগে "$0 upfront" লেখা ছিল। **সেটা ভুল ছিল।** Fazio স্পষ্ট বলেছেন: *"Never start with a client for zero dollars at all... 99% of those people will just never pay you on performance. **They're tire kickers.**"* পূর্ণ প্রমাণ `07-FAZIO-SYSTEM.md`-এ।

**🟢 Offer #1 — Phase 1 (Day 1–30), সব নতুন ক্লায়েন্ট**

> **$350/month tech fee + $300 per qualified meeting that shows up. No setup fee.**
> The $350 goes entirely to domains, inboxes, and lead data — I'll show you the receipts.
> No setup fee. No contract. Cancel anytime.
> No-shows don't count. Capped at 15 meetings/month.

কেন এই কাঠামো:

- **$350/mo = tire kicker ফিল্টার।** যে প্রথম মাসের $350 দিতে রাজি না, সে $300/meeting-ও কোনোদিন দেবে না
- **$350 আসলেই তোমার খরচ ঢাকে** (domains + inboxes + leads) → তুমি নিজের টাকায় খাটছো না
- **Guarantee লাগে না।** Fazio: *"The performance structure **is** the guarantee."*
- ১০ meeting/mo = $350 + (১০ × $300) = **$3,350/mo প্রতি ক্লায়েন্ট** (recurring)
- ইমেইলে ক্লোজ হয় — ক্লায়েন্টের সর্বোচ্চ ঝুঁকি এক মাসের $350

**🟡 Offer #2 — Phase 3 (Day 61+), ২–৩ case study আসার পর**

> **$2,000–2,500/month retainer**, performance উপরে stack করা।
> Fazio: *"New clients should be quoted on retainers... normally a gradual transition from ~$2k up to ~$5k."*

**🔵 Offer #3 — যখন close rate ধরে রাখতে পারো**

> **Quarterly billing** — ৩ মাস একসাথে আগে।
> কারণ ফল আনতে ৩ মাস লাগে, আর এতে churn আগেই আটকে যায়।
> ⚠️ close rate অর্ধেক হয়ে গেলে সাথে সাথে ফিরে যাও — মানে যথেষ্ট case study হয়নি।

### 📅 বাকি সার্ভিসগুলো বাতিল না — পরে (Upsell Ladder)

তোমার পুরনো প্ল্যানের MCTB, LSA, DBR — এগুলো খারাপ আইডিয়া না। **ক্রম ভুল ছিল।** পূর্ণ যুক্তি `00-POSTMORTEM.md`-এ।

| কখন | কী | কেন তখন |
|---|---|---|
| **মাস ১–৩** | Cold email appointments ($300/appt) | **১০০% তোমার নিয়ন্ত্রণে** — কোনো dependency নেই |
| **মাস ৪–৬** | **DBR by email** — +$500–1,000/mo | একই স্কিল, TCPA ঝুঁকি নেই, ক্লায়েন্টের ডেটা আছেই |
| **মাস ৬+** | MCTB setup (ক্লায়েন্টের EIN-এ) — +$300/mo | তখন সম্পর্ক আছে, তারা A2P কাগজ দেবে |
| **মাস ৬+** | LSA setup + management — +$500/mo add-on | onboarding bonus হিসেবে, রিটেইনারের ভিত্তি হিসেবে না |

> 🚨 **DBR সবসময় email-এ, SMS-এ না।** পুরনো লিডে SMS = TCPA, প্রতি মেসেজে $৫০০–$১,৫০০ ক্ষতিপূরণ, আর দায় পড়ে **ক্লায়েন্টের ঘাড়ে** (brand তাদের EIN-এ রেজিস্টার্ড)। CAN-SPAM (email) হলো opt-out ভিত্তিক — ঝুঁকি অনেক কম।

### যা তুমি **কখনো** বিক্রি করবে না
- ❌ Facebook/Google Ads management (ad budget + call লাগে)
- ❌ Website design (scope creep, endless revisions)
- ❌ "Full digital marketing" (undeliverable)
- ❌ SEO রিটেইনারের ভিত্তি হিসেবে (৬ মাস লাগে result দেখাতে)
- ❌ Revenue guarantee ("$30-50k/mo in 90 days") — তুমি ক্লায়েন্টের sales team নিয়ন্ত্রণ করো না

---

## অংশ ৪: টাকার অংক — বাস্তব সংখ্যা

### খরচ (মাসিক)

| আইটেম | পরিমাণ | খরচ |
|---|---|---|
| Domains (.com, Porkbun/Cloudflare) | ৪টা | ~$40 (এককালীন/বছর) |
| Inboxes (reseller Google Workspace) | ১২টা @ $2.5–4 | $30–48/mo |
| Sequencer (Instantly Growth বা Smartlead Basic) | ১ | $37–39/mo |
| Email verification (MillionVerifier PAYG) | ~২০k credits | ~$20 (এককালীন) |
| Lead data (Apollo free → paid পরে) | | $0–49/mo |
| AI (Claude Code — তোমার আছে) | | $0 extra |
| **মোট মাস ১** | | **~$130–180** |
| **মোট মাস ২** | | **~$70–130** |

**২ মাসে মোট: ~$250–300।** এটা তোমার বাজেটে ফিট করে।

### ভলিউম ও রেজাল্ট (বাস্তবসম্মত, hype না)

```
১২ inbox × ১৫ email/day        = ১৮০ emails/day
                                = ~৩,৯০০ emails/month

Reply rate (২০২৬ বাস্তবতা)      = ১–৩%  → ৪০–১২০ replies
Positive reply                  = ০.৩–০.৮% → ১২–৩০ interested
Real conversation               = ৫–১২
Client closed                   = ১–২
```

**⚠️ সত্য কথা:** প্রথম ক্লায়েন্ট কোল্ড ইমেইল থেকে আসতে **৪৫–৭৫ দিন** লাগবে (ওয়ার্মআপ ১৪ দিন + সেন্ডিং ৩০-৪৫ দিন)। এটাই কারণ কেন **প্যারালাল ম্যানুয়াল ট্র্যাক** বাধ্যতামূলক — দেখো `05-90-DAY-PLAN.md`।

---

## অংশ ৫: তোমার দুর্বলতা — ইংরেজি ও কল

### সত্যিটা বলি
**Call-less closing সম্ভব** — কিন্তু এটা তোমার সিলিং কমায়। $2,500/mo+ ডিলে বেশিরভাগ বায়ার একবার হলেও মুখ দেখতে চায়।

### তিন স্তরের সমাধান

**Layer 1 — এখনই (Async video)**
Live call না, **Loom recording**। তুমি স্ক্রিপ্ট লিখবে, ১০ বার রিটেক করবে, তারপর পাঠাবে। এতে তুমি human হয়ে ওঠো, কিন্তু pressure নেই।
→ প্রতিটা positive reply এর পর একটা ৩-৪ মিনিটের personalized Loom পাঠাও।

**Layer 2 — এখনই (Written close)**
Positive reply → Loom + এক পাতার লিখিত proposal → "Reply YES and I'll send the agreement." দেখো `03-SCRIPTS.md`।

**Layer 3 — ৯০ দিনে (আসল ফিক্স)**
প্রতিদিন **২০ মিনিট** Claude-এর ভয়েস মোডে ইংরেজিতে sales roleplay করো। বিষয়: objection handling, discovery questions। এটা optional না — এটা তোমার scoreboard-এ একটা daily task।
**তোমার ইংরেজি লেখা যথেষ্ট ভালো। বলাটাও ৯০ দিনে যথেষ্ট ভালো হবে — যদি রোজ করো।**

---

## অংশ ৬: এক লাইনে সিদ্ধান্ত

> **আমি US-এর commercial roofing contractor-দের জন্য cold email দিয়ে property manager appointments বুক করি — pay per appointment, no retainer, no risk. আর আমি নিজেকেই এই সিস্টেম দিয়ে বিক্রি করি।**

এই এক লাইনটা মুখস্থ করো। ৯০ দিন এটা বদলাবে না।

---

**পরের ফাইল:** [02-INFRASTRUCTURE.md](02-INFRASTRUCTURE.md) — কেন ৭৫% স্প্যামে গেল ও কীভাবে ঠিক করবে
