# ০২ — ইনফ্রাস্ট্রাকচার: কেন ৭৫% স্প্যামে গেল, কীভাবে ঠিক করবে

---

## অংশ ১: স্প্যাম ডায়াগনোসিস

> ### 🔬 "টেকনিকাল সমস্যা ছিল না, spam word ছিল" — এটা নিয়ে
>
> **spam word একটা আসল ফ্যাক্টর, কিন্তু ৭৫% স্প্যামের জন্য যথেষ্ট না।** ২০২৬-এর ফিল্টারিং ক্রম:
>
> ```
> ১. Sender reputation      ← সবচেয়ে ভারী
> ২. Authentication (SPF/DKIM/DMARC)
> ৩. List quality ও engagement
> ৪. Sending behavior (ভলিউম, গতি)
> ─────────────────────────────
> ৫. Content / trigger words  ← সবচেয়ে হালকা
> ```
>
> শিল্পের গবেষণা যা বলছে:
> - *"Modern filters at Gmail, Outlook, and Yahoo **score the sender first and the words last.**"*
> - *"**A pre-warmed inbox with good reputation can deliver emails containing most trigger words to the primary inbox, while a fresh unwarmed inbox will land in spam even with perfectly clean copy.**"*
> - *"If authentication is broken or sender reputation is low, rewriting subject lines and removing spam words will produce **marginal improvements at best.**"*
>
> **আসল কথা:** তুমি জানো না কী কারণে হয়েছিল — কারণ **তুমি কখনো মাপোনি।** Google Postmaster Tools ছিল না, seed test ছিল না। "টেকনিকাল সমস্যা ছিল না" একটা অনুমান, পর্যবেক্ষণ না।
>
> ⚠️ **কেন এটা গুরুত্বপূর্ণ:** যদি তুমি ধরে নাও কারণটা ছিল শব্দ, তাহলে এই মাসটা কপি ঠিক করতে কাটাবে আর একই জায়গায় পৌঁছাবে। **তাই এবার আমরা তর্ক করব না — মাপব।** নিচের অংশ ২.৫ দেখো।
>
> ✅ **তোমার পয়েন্টটা যেখানে ঠিক:** কপি অবশ্যই পরিষ্কার হতে হবে। `03-SCRIPTS.md`-এর ইমেইলগুলোতে কোনো hype, কোনো "FREE", "GUARANTEED", "ACT NOW", কোনো caps, কোনো exclamation নেই। ওটা মানলেই শব্দের দিকটা সমাধান।

তোমার এপ্রিলের ক্যাম্পেইন কেন ফেইল করল — সম্ভাব্য কারণ, সবচেয়ে বেশি সম্ভাবনা থেকে কম:

### 🔴 কারণ ১: প্রতি ইনবক্সে ভলিউম বেশি (৮০% সম্ভাবনা এটাই)
বেশিরভাগ বিগিনার ৩-৪টা ইনবক্স কিনে দিনে ৫০-১০০ ইমেইল পাঠায় প্রতিটা থেকে। ২০২৬-এ এটা instant spam।

**নিয়ম: প্রতি ইনবক্স থেকে দিনে সর্বোচ্চ ১৫টা। কখনো ২০ ছাড়াবে না।**
বেশি ভলিউম চাইলে বেশি ইনবক্স, বেশি ইমেইল/ইনবক্স না।

### 🔴 কারণ ২: Open tracking / link tracking চালু ছিল
Tracking pixel মানে একটা invisible image যা tracking domain এ hit করে। ২০২৬-এ Gmail ও Outlook এটাকে spam signal হিসেবে ধরে।

**নিয়ম: Open tracking OFF। Link tracking OFF। প্রথম ইমেইলে কোনো লিংক নয়।**

### 🔴 কারণ ৩: লিস্ট ভেরিফাই করোনি
Apollo/scraper থেকে raw email নিলে ১৫-৩০% invalid বা catch-all। ৩% এর বেশি bounce = domain reputation শেষ।

**নিয়ম: প্রতিটা লিস্ট MillionVerifier/Bouncer দিয়ে ভেরিফাই। শুধু "Valid" রাখো। Catch-all আলাদা ক্যাম্পেইনে, খুব কম ভলিউমে।**

### 🟠 কারণ ৪: DMARC ছিল না বা ভুল ছিল
২০২৫-২০২৬ থেকে Google, Yahoo, Microsoft — তিনজনই SPF + DKIM + **DMARC** (aligned, passing) বাধ্যতামূলক করেছে। DMARC না থাকলে Outlook সরাসরি Junk এ ফেলে, এবং এখন reject-ও করে।

### 🟠 কারণ ৫: HTML, ইমেজ, সিগনেচার, লম্বা ইমেইল
Plain text ছাড়া কিছু নয়। কোনো লোগো নয়, কোনো fancy signature নয়, কোনো bold/color নয়।

### 🟠 কারণ ৬: ওয়ার্মআপ বন্ধ করে দিয়েছিলে
ওয়ার্মআপ এককালীন কাজ না। ক্যাম্পেইন চলাকালীনও ওয়ার্মআপ চালু রাখতে হয় (peak volume এর ~১৫%)।

### 🟡 কারণ ৭: Main domain থেকে পাঠিয়েছিলে
কখনোই তোমার আসল ব্র্যান্ড ডোমেইন থেকে কোল্ড ইমেইল পাঠাবে না। শুধু আলাদা কেনা lookalike domain।

---

## অংশ ২: সঠিক সেটআপ (ধাপে ধাপে)

### ধাপ ১: ডোমেইন কেনো (Day 1)

তোমার main brand domain একটা লাগবে (যেমন `dihandigital.com`) — এটা **শুধু website এর জন্য**, কখনো sending এ না।

তারপর ৪টা **sending domain** কেনো (Porkbun বা Cloudflare Registrar — সস্তা, ~$10/yr):

```
dihandigital.co
trydihan.com
dihandigitalhq.com
godihan.com
```

**নিয়ম:**
- সব `.com` / `.co` — কখনো `.xyz`, `.online`, `.info`, `.top` নয় (auto-spam)
- Main domain এর সাথে মিল থাকতে হবে (brand consistency)
- Domain privacy ON

### ধাপ ২: ইনবক্স কেনো (Day 1)

প্রতি domain এ **৩টা** ইনবক্স। ৪ domain × ৩ = **১২ inbox**।

```
bayazid@trydihan.com
b.ahmed@trydihan.com
dihan@trydihan.com
```

**💰 দাম তুলনা (২০২৬ যাচাই করা):**

| উৎস | প্রতি inbox/মাস | ১২ inbox |
|---|---|---|
| **Google Workspace reseller** ⭐ | **$2.50–4** | **$30–48** |
| Instantly DFY (Google account) | $5 + $15/domain/yr | $60 |
| Google থেকে সরাসরি | $7.20 | $86 |

**⭐ Reseller নাও।** নাম: **LiteMail · ColdInfra · Maildoso · Mailscale · Puzzle Inbox** — সবাই আসল Google Workspace অ্যাকাউন্ট দেয়, ~$2.50 থেকে।

> **নোট:** Instantly-র "DFY email setup" আসলে আছে ($5/Google account/mo + $15/domain/yr) — ওরা DNS-ও বসিয়ে দেয়। কিন্তু **তোমার ডোমেইন আগে থেকেই কেনা আছে, তাই reseller প্রায় অর্ধেক দামে পড়বে।** DNS নিজে বসাতে ৩০ মিনিট লাগবে — নিচের ধাপ ৩ হুবহু অনুসরণ করো।

**⚠️ এড়াও:** সস্তা "unlimited SMTP" প্যাকেজ — shared IP নোংরা থাকে।

**Mix রাখো:** ৯টা Google + ৩টা Microsoft/Outlook। US contractor-দের অনেকে Outlook ব্যবহার করে, আর Microsoft-এর ফিল্টার সবচেয়ে কড়া (average inbox placement ~৭৫%)।

### ধাপ ৩: DNS সেটআপ (Day 1 — এটা ভুল হলে সব শেষ)

প্রতিটা sending domain এ:

**১. SPF record**
```
Type: TXT
Host: @
Value: v=spf1 include:_spf.google.com ~all
```

**২. DKIM** — Google Admin Console → Apps → Google Workspace → Gmail → Authenticate email → Generate → দেওয়া TXT record DNS এ বসাও (2048-bit)

**৩. DMARC**
```
Type: TXT
Host: _dmarc
Value: v=DMARC1; p=none; rua=mailto:dmarc@dihandigital.com; fo=1
```
> শুরুতে `p=none` (monitoring)। ৩০ দিন পর `p=quarantine` এ যাও।

**৪. MX records** — provider যা দেয়

**৫. Custom tracking domain** — লাগবে না, কারণ tracking বন্ধ থাকবে

**৬. Domain forwarding** — প্রতিটা sending domain কে main site এ 301 redirect করো (খালি domain = spam signal)

**✅ ভেরিফাই করো:** [mxtoolbox.com](https://mxtoolbox.com) এ প্রতিটা domain চেক করো — SPF ✅ DKIM ✅ DMARC ✅ Blacklist ❌

### ধাপ ৪: ওয়ার্মআপ (Day 2 → Day 16)

Instantly/Smartlead এর built-in warmup চালু করো প্রতিটা ইনবক্সে।

| দিন | Warmup emails/day | Campaign emails/day |
|---|---|---|
| ১–৩ | ৪ | ০ |
| ৪–৭ | ৮ | ০ |
| ৮–১১ | ১৪ | ০ |
| ১২–১৪ | ২০ | ০ |
| **১৫–২১** | ২০ (চালু রাখো) | **৫** |
| ২২–২৮ | ২০ | **১০** |
| ২৯+ | ১৫ | **১৫ (max)** |

**সেটিংস:**
- Reply rate: 30–40%
- Warmup filter tag: ON
- **কখনো warmup বন্ধ করবে না** — ক্যাম্পেইন চলাকালীনও চলবে

> Microsoft এর নিয়ম: নতুন domain ১৪ দিন বয়স হওয়ার আগে bulk পাঠানো যাবে না, আর প্রথম ৩০ দিনে দিনে ২০০ এর বেশি না। আমাদের প্ল্যান এই সীমার অনেক নিচে — নিরাপদ।

### ধাপ ৫: Inbox placement টেস্ট (Day 14 ও Day 21)

**GlockApps** বা **MailReach** দিয়ে seed test চালাও।

| রেজাল্ট | কী করবে |
|---|---|
| Gmail inbox ≥ ৮৫% | ✅ scale করো |
| Gmail inbox ৭৫–৮৫% | ⚠️ ভলিউম একই রাখো, copy ঠিক করো |
| Gmail inbox < ৭৫% | 🔴 ভলিউম ৪০% কমাও, ৪ দিন extra warmup, আবার টেস্ট |

**এই টেস্ট না করে কখনো scale করবে না।** এপ্রিলে তুমি এটা করোনি — তাই ১ মাস পর জানলে।

---

### ধাপ ৫.৫: 🔬 Google Postmaster Tools (Day 1-এ সেটআপ, ফ্রি)

**এটাই সেই যন্ত্র যা তোমার "spam word নাকি technical" প্রশ্নের উত্তর দেবে — মতামত দিয়ে না, Google-এর নিজের ডেটা দিয়ে।**

```
১. postmaster.google.com-এ যাও
২. প্রতিটা sending domain যোগ করো
৩. TXT record দিয়ে verify করো (DNS-এ, ৫ মিনিট)
৪. ডেটা আসতে ৪৮–৭২ ঘণ্টা লাগে
```

**Google তোমাকে যা দেখাবে:**

| মেট্রিক | কী বলে | নিরাপদ সীমা |
|---|---|---|
| **Domain reputation** | Bad / Low / Medium / High | **High বা Medium** |
| **IP reputation** | একই স্কেল | High |
| **Spam rate** | কতজন "report spam" চাপছে | **< ০.১%** |
| **Authentication** | SPF/DKIM/DMARC pass % | **১০০%** |
| **Delivery errors** | reject/defer হার | ~০% |

**এটাই চূড়ান্ত মীমাংসা:**
```
Authentication ১০০% pass + Domain reputation High
  কিন্তু তবুও স্প্যামে যাচ্ছে
        → হ্যাঁ, তখন কপি/শব্দই সমস্যা ✅ তোমার তত্ত্ব সঠিক

Authentication ফেল অথবা reputation Low/Bad
        → সমস্যা ইনফ্রাস্ট্রাকচার, শব্দ না
```

> ⚠️ **Postmaster Tools-এর ডেটা দেখাতে দিনে অন্তত ~১০০টা ইমেইল একই ডোমেইন থেকে Gmail-এ যেতে হয়।** তাই warmup চলাকালীনই সেটআপ করে রাখো — Day 20-এর দিকে ডেটা দেখা শুরু করবে।

**খরচ: $0। এপ্রিলে এটা থাকলে তুমি ৩ সপ্তাহ আগেই জানতে।**

---

## অংশ ৩: চলাকালীন নিয়ম (Non-negotiable)

```
✅ প্রতি inbox দিনে সর্বোচ্চ ১৫ email
✅ Plain text only — no HTML, no images, no signature block
✅ প্রথম email এ কোনো link নেই। ৩য় email এর আগে কোনো link নয়
✅ Open tracking OFF, link tracking OFF
✅ প্রতি email এর মধ্যে ৯০–২০০ সেকেন্ড random delay
✅ শুধু Mon–Thu পাঠাও (Fri/weekend এ contractor রা ইনবক্স খোলে না)
✅ Sending window: 8:00 AM – 4:00 PM প্রসপেক্টের টাইমজোনে
✅ Bounce rate > ৩% হলে সাথে সাথে ক্যাম্পেইন থামাও, লিস্ট পরিষ্কার করো
✅ প্রতি সপ্তাহে blacklist চেক (mxtoolbox)
✅ Unsubscribe: text-based — "Not a fit? Just reply 'no' and I'll close the file."
```

### CAN-SPAM কমপ্লায়েন্স (US আইন — ঐচ্ছিক না)
- ভুয়া "From" নাম বা subject line নয়
- একটা বৈধ physical address থাকতে হবে (footer এ, plain text এ)
- Opt-out এর সুযোগ থাকতে হবে, ১০ দিনের মধ্যে সম্মান করতে হবে

---

## অংশ ৪: লিড লিস্ট বানানো

### Commercial roofing contractors খোঁজার সোর্স

| সোর্স | কীভাবে |
|---|---|
| **Apollo.io** (free/basic) | Industry: Construction → Keywords: "commercial roofing" → Employees 10–200 → Location: US → Title: Owner, President, VP, GM |
| **Google Maps scrape** | "commercial roofing contractors [city]" — top 100 US metro |
| **NRCA member directory** | nrca.net — National Roofing Contractors Association |
| **RoofingContractor.com Top 100** | industry list |
| **BBB accredited roofing, commercial** | bbb.org |
| **LinkedIn Sales Navigator** (১ মাস trial) | Title + industry filter |

### ফিল্টারিং (গুরুত্বপূর্ণ — গার্বেজ লিস্ট = স্প্যাম)

```
✅ Employees: 10–200 (খুব ছোট = টাকা নেই; খুব বড় = in-house team আছে)
✅ Website আছে এবং live
✅ "Commercial" শব্দটা তাদের সাইটে আছে
✅ Owner/President/VP এর নাম ও ইমেইল পাওয়া যায়
✅ Verified email only (MillionVerifier)
❌ generic info@ / office@ (শুধু fallback হিসেবে)
❌ franchise/marketplace (Angi, Networx ইত্যাদি)
```

**টার্গেট:** ৩,০০০–৫,০০০ verified contact। এটা ১-২ মাসের জ্বালানি।

---

## অংশ ৫: টুল স্ট্যাক (চূড়ান্ত)

| কাজ | টুল | খরচ |
|---|---|---|
| Sequencer + warmup | **Instantly Growth** ($37/mo) বা Smartlead Basic ($39/mo) | $37 |
| Domains | Porkbun / Cloudflare Registrar | ~$40/yr |
| Inboxes | reseller Google Workspace, ১২টা | $30–48/mo |
| Email verification | MillionVerifier (pay-as-you-go) | ~$20 এককালীন |
| Lead data | Apollo (free → $49 Basic) | $0–49 |
| Placement test | GlockApps (free tier) / MailReach | $0–25 |
| CRM | **Google Sheets** (এখন যথেষ্ট, পরে HubSpot free) | $0 |
| Video | **Loom free** (৫ মিনিট পর্যন্ত) | $0 |
| Payments | **Stripe / Wise / Payoneer** | 0 |
| Contracts | **PandaDoc free** বা simple PDF + email confirmation | $0 |
| AI ব্রেইন | **Claude Code** (তোমার আছে) | $0 extra |

**❌ এখন কিনবে না:** Clay ($149+), ListKit, Apollo Pro, n8n Cloud, GoHighLevel, Make.com। এগুলো ৩য়/৪র্থ ক্লায়েন্টের পর।

---

**পরের ফাইল:** [03-SCRIPTS.md](03-SCRIPTS.md) — সব copy ও script
