# ০৩ — সব স্ক্রিপ্ট ও কপি
*এগুলো টেমপ্লেট, কপি-পেস্ট রোবট না। প্রতি ২ সপ্তাহে ডেটা দেখে বদলাও।*

---

## অংশ ১: কোল্ড ইমেইল সিকোয়েন্স

> 🔴 **সংশোধিত ৩১ জুলাই ২০২৬।** আগের সংস্করণ খুব "চতুর" ছিল। Fazio-র নিয়ম:
> *"**The script you use IS your offer.** Literally that's it. State what your offer is. **Don't be clever and speak like a corporate jargon weirdo.**"*
> পুরো যুক্তি `07-FAZIO-SYSTEM.md`-এ।

### গঠনের নিয়ম
```
Subject: ১–৩ শব্দ, ছোট হাতের অক্ষর, কোনো hype নেই
Body:    ৩০–৭০ শব্দ। মোবাইলে ৩ সেকেন্ডে পড়া যায়
OFFER:   প্রথম বা দ্বিতীয় লাইনেই। লুকাবে না, বিল্ড-আপ করবে না।
Links:   Email ১ ও ২ এ শূন্য
CTA:     এমন প্রশ্ন যার উত্তর "yes" এক শব্দে দেওয়া যায়
Tone:    বন্ধুকে টেক্সট করার মতো। "We are friends. I can help you."
```

> 🔑 **বেসলাইন (Fazio-র হুবহু ভাষা)** — কোনো কিছু কাজ না করলে এটাতে ফিরে যাও:
> *"Hey {name}, I have a performance-based cold email offer where you only pay for qualified leads to show up on your calendar. Open to taking a look?"*

---

> 🟢 **LIVE সিকোয়েন্স — ২ সেপ্টেম্বর ২০২৬ থেকে এটাই সত্য।**
> Smartlead campaign: **"Commercial Roofing Survey Campaign 1st"**, ৪টা sequence, একই thread।
> আগের `performance` subject-এর ৫-ইমেইল সংস্করণ **পরিত্যক্ত** — আর ব্যবহার করবে না, রেফারেন্সও করবে না।
> এই সিকোয়েন্সই Alan Castle (২১ আগস্ট) আর Kirk Mannor (৩১ আগস্ট) — দুইটা positive reply এনেছে।

### 📧 Email 1 — Day 0

```
Subject: flat roof surveys

Hi {{first_name}},

TPO or EPDM, 10+ years old — does {{company_name}} still take that kind of commercial flat roof work?

I book roof condition surveys with facility managers at buildings like that. Maintenance budget, not replacement bids.

You pay per meeting that actually shows up — not per lead.

One roofer per metro.

Worth seeing the criteria?

Dihan
```

> **কেন কাজ করে:** প্রথম লাইন একটা প্রশ্ন যার উত্তর ৩ শব্দে দেওয়া যায় (Alan হুবহু "Yes we do" লিখেছিল)। "TPO or EPDM, 10+ years old" = insider ভাষা, marketer লিখতে পারে না। "Maintenance budget, not replacement bids" = সে জানে replacement bid মানে ৫ জনের সাথে দর যুদ্ধ, maintenance budget মানে বেশি margin। "not per lead" আগেই lead-seller আপত্তি মেরে দেয়।

---

### 📧 Email 2 — Day 3 (একই thread)

```
{{first_name}} — one thing I should have said.

These aren't leads. It's a specific facility manager at a specific building, booked on your calendar for a roof walk.

Most roofers I talk to have been burned buying leads. That's why you only pay when someone actually shows.

Tell me your metro and I'll send five of the buildings. No charge — just so you can see they're real.

Dihan
```

> 🟡 **CTA বদলানো হয়েছে ২ সেপ্টেম্বর ২০২৬ — কিন্তু Consulti-তে US facility manager টানা যায় কিনা যাচাইয়ের আগে Smartlead-এ বসাবে না।** যাচাই না হলে পুরনো `Still worth a look?`-এ ফিরে যাবে।
>
> আগের অবস্থা: **সিকোয়েন্সের সবচেয়ে দুর্বল CTA** — "Tell me your metro and I'll send five of the buildings. No charge — just so you can see they're real."-এ উত্তর দিলে সে কিছুই পায় না। এখানেই free-sample অফার বসানোর জায়গা।

---

### 📧 Email 3 — Day 7 (একই thread)

```
{{first_name}},

Around year 12–15, EPDM starts pulling away at the flashings. Ponding areas speed it up. Most building owners don't notice until water is already inside.

That's the window a condition survey opens — before the crisis, before the budget closes.

Those are the buildings on my list. Want to see the criteria?

Dihan
```

> সিকোয়েন্সের সবচেয়ে শক্ত technical proof। Kirk ঠিক এই ইমেইলটার উত্তর দিয়েছিল।
> 🔴 **যাচাই করো:** Smartlead-এ merge tag `{{first_name}}` ঠিক আছে কিনা — doc-এ `{{first_name}]` টাইপো আছে (শেষে `]`)। ভুল থাকলে prospect আক্ষরিক `{{first_name}]` দেখবে।

---

### 📧 Email 4 — Day 12 (একই thread, Breakup)

```
{{first_name}} — closing this out.

If commercial survey meetings aren't something you need right now, that's a fine answer and I'll stop.

If it's just bad timing, reply "later" and I'll check back in a few months.

Either way, appreciate you reading.

Dihan
```

> Breakup ইমেইল সিকোয়েন্সের সবচেয়ে বেশি reply আনে। এটা **আছে** — নতুন করে যোগ করার দরকার নেই।

---

## অংশ ২: রিপ্লাই হ্যান্ডলিং (তোমার ইংরেজি সমস্যার আসল সমাধান)

**প্রতিটা reply ২ ঘণ্টার মধ্যে উত্তর দাও।** Speed-to-lead তোমার একমাত্র edge।

### Reply Type A: "Tell me more" / "Send info"

```
{{first_name}} — appreciate you replying.

Rather than a wall of text, I recorded a 3-minute walkthrough for
{{company}} specifically: [Loom link]

Short version:
· I build a dedicated outbound system in your name — domains,
  inboxes, lists, copy, all of it
· I target {{their_buyer}} and handle every reply
· You get meetings on your calendar
· $350 a month covers the infrastructure. $300 per meeting that shows. No setup fee.

If it looks right, reply "start" and I'll send the one-page
agreement today.

Bayazid
```

### Reply Type B: "How much?" / "What's the price?"

```
$350 a month, which goes to domains, inboxes and lead
data — I'll show you the invoices. Then $300 per qualified meeting
that actually shows up.

Qualified means: decision-maker, on your calendar, with budget and
timeline already discussed. No-shows don't count.

No contract, cancel anytime. I cap it at 15 meetings/month so I
don't flood your team.

Want the one-pager?
```

### Reply Type B2: "Do you have case studies?" ⭐

*(Fazio-র হুবহু ভাষা — মুখস্থ করো)*

```
I'm newer to this as a formal agency, so I don't have client case
studies yet.

What I do have is a specific process I've built around this, and
I'm confident enough in it that I'll put my money where my mouth
is: you only pay me when a meeting actually shows up.

If I get you nothing, I've made nothing. That's the guarantee.

Want to see how the system works?
```

> 🔑 তারা case study চাইছে না। তারা জিজ্ঞেস করছে *"এতে আমার ক্ষতি হওয়ার সম্ভাবনা আছে?"* — **ঝুঁকির উত্তর দাও, প্রমাণের না।** ক্ষমা চাইবে না, অতিরিক্ত ব্যাখ্যা করবে না।

### Reply Type C: "We already have someone / we get enough work"

```
Totally fair — most good commercial roofers do.

The reason I still reach out: referral pipeline is the best kind
right up until the month it isn't. Having a second channel running
in the background costs you nothing here, because you only pay per
meeting.

Want me to just run it quietly for 30 days so you can see the
quality?
```

### Reply Type D: "Not interested"

```
Understood — I'll close the file.

One last thing: if you ever want the list of property managers I
pulled for {{their_metro}}, say the word and I'll send it over,
no strings.

Good luck with the season.
```
> ⚠️ এই "free list" move টা অনেক সময় ডিলকে ফিরিয়ে আনে। এবং না আনলেও goodwill তৈরি করে।

### Reply Type E: "Can we hop on a call?" (তোমার ভয়ের রিপ্লাই)

**এড়াবে না — কিন্তু নিজের শর্তে নাও।**

```
Happy to. Two options, whichever's easier for you:

1. I send a 5-minute Loom answering your top 3 questions — you
   watch whenever, reply with anything else. Most people prefer
   this.
2. A 15-minute call. Here's my calendar: [link]

Either way I'll have the plan for {{company}} written up first so
we're not starting from scratch.
```

**যদি সে call ই চায় — নাও।** প্রস্তুতি:
- আগে থেকে ৫টা প্রশ্ন লিখে রাখো
- একটা one-page script খোলা রাখো স্ক্রিনে
- "Do you mind if I share my screen?" — screen share তোমাকে বাঁচাবে
- প্রথম লাইন: *"Before we start — my English is my second language, so if I speak slowly, that's why. I'll make sure everything's in writing after."* → এটা বললে pressure ৮০% কমে যায় এবং মানুষ সহানুভূতিশীল হয়

---

## অংশ ৩: Call-less ক্লোজ (৩ ধাপ)

```
ধাপ ১  Positive reply
       ↓ (২ ঘণ্টার মধ্যে)
ধাপ ২  Personalized Loom (৩–৪ মিনিট) + লিখিত one-pager
       ↓ (২৪ ঘণ্টা)
ধাপ ৩  "Reply START and I'll send the agreement" → PandaDoc/PDF
       → Stripe payment link → onboarding form
```

### Loom স্ক্রিপ্ট (মুখস্থ করো, রিটেক করো যতবার লাগে)

```
0:00  "Hey {{name}}, Bayazid here — this is just for you and
       {{company}}, so it's short."

0:15  [তাদের ওয়েবসাইট screen share করো]
      "I looked at your site. You do {{X}}. So the buyer you
       actually want is {{property manager type}}."

1:00  [Apollo/লিস্ট screen share করো]
      "Here are 340 property managers in {{their metro}} who
       manage commercial buildings over 20,000 sq ft. This is
       the list I'd start with."
      ← এটাই সবচেয়ে শক্তিশালী মুহূর্ত। তুমি কাজটা আগেই করে দেখাচ্ছো।

2:15  "I write the emails, send from a domain in your name,
       handle the replies, and hand you the meeting when they're
       ready to talk numbers."

3:00  "$300 when someone shows up. Zero if nobody does. Reply
       'start' and I'll send the agreement today. That's it."
```

**⚠️ সবচেয়ে গুরুত্বপূর্ণ:** Loom পাঠানোর আগে **আসলেই লিস্টটা বানাও**। ৩০ মিনিট লাগবে। এটা তোমাকে ৯৫% competitor থেকে আলাদা করে দেবে।

---

## অংশ ৪: ম্যানুয়াল আউটরিচ (Day 1 থেকে — ওয়ার্মআপের জন্য অপেক্ষা নয়)

কোল্ড ইমেইল ওয়ার্মআপ হতে ১৪ দিন। ততদিন বসে থাকা যাবে না।

### LinkedIn (দিনে ২০টা connection — সম্পূর্ণ ফ্রি)

**Connection request (নোট ছাড়া পাঠাও — accept rate বেশি)**

**Accept করার পর, Day 1:**
```
Thanks for connecting, {{first_name}}.

Random question — where does most of {{company}}'s commercial work
come from right now? Referrals, or are you running outbound too?
```
> এটা pitch না, প্রশ্ন। মানুষ প্রশ্নের উত্তর দেয়, pitch এর না।

**উত্তর দিলে, Day 2:**
```
Makes sense. I build outbound pipelines for commercial roofers —
cold email to property managers and facility directors, paid per
booked meeting instead of a retainer.

I actually pulled a list of {{N}} property managers in
{{their_metro}} this week. Want it? No pitch attached — just
curious if the segment looks right to you.
```
> **Free value first.** এটাই lead magnet। লিস্টটা AI দিয়ে ১৫ মিনিটে বানানো যায়।

### Facebook Groups (US contractor group গুলোতে বিশাল activity)

যোগ দাও: *Roofing Insights*, *Commercial Roofing Contractors*, *Contractor Growth Network*, *Roofing Business Owners*

**নিয়ম: ২ সপ্তাহ শুধু value দাও, কিছু বিক্রি করবে না।**
- মানুষের marketing প্রশ্নের উত্তর দাও (তুমি জানো — AI দিয়ে ভালো উত্তর লিখতে পারো)
- সপ্তাহে ১টা পোস্ট: "I pulled 200 property managers in Dallas who manage 20k+ sq ft commercial. Comment 'list' and I'll send it free."
  → এটা inbound লিড আনে, শূন্য খরচে

### Upwork (দ্রুত ক্যাশ + রিভিউ — লজ্জার কিছু নেই)

- Profile: "Cold Email & B2B Appointment Setting for Contractors"
- দিনে ৫টা proposal, শুধু "cold email" / "lead generation" / "appointment setting" keyword এ
- প্রথম ২টা কাজ কম দামে নাও শুধু ৫-star review এর জন্য
- **এটা তোমাকে চলার টাকা দেবে যখন কোল্ড ইমেইল ওয়ার্মআপ হচ্ছে**, এবং real testimonial দেবে

---

## অংশ ৫: অনবোর্ডিং (ক্লোজ হওয়ার পর)

ইমেইলে একটা Google Form পাঠাও:

```
1. Company legal name + physical address (CAN-SPAM এর জন্য)
2. Service areas (cities/counties)
3. Building types you want (retail, industrial, multifamily, schools)
4. Minimum job size you'll take
5. 3 recent projects with photos (proof হিসেবে ব্যবহার করব)
6. Your calendar link (Calendly)
7. Who takes the meeting — name, title, email, phone
8. Anything you will NOT do
```

**তারপর তুমি:**
1. তাদের নামে ২টা lookalike domain কেনো (তাদের খরচে, ~$20)
2. ৬টা inbox, ১৪ দিন warmup
3. ততদিনে লিস্ট + কপি বানাও, তাদের approval নাও
4. Day 15 এ সেন্ডিং শুরু
5. **প্রতি শুক্রবার একটা লিখিত রিপোর্ট** (AI বানাবে): sent / replies / meetings / next week's plan

> 🔑 **সাপ্তাহিক রিপোর্টই retention।** ক্লায়েন্ট রেজাল্টের জন্য যতটা না, communication এর অভাবে তার চেয়ে বেশি চলে যায়।

---

**পরের ফাইল:** [04-AI-SYSTEM.md](04-AI-SYSTEM.md) — AI কীভাবে সব চালাবে
