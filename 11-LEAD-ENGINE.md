# ১১ — Lead Engine: মাসে ১,০০০–২,০০০ ভেরিফাইড লিড
*তুমি ঠিক বলেছো — ১০টা লিড দিয়ে হবে না। এই ফাইলটা সেটার সমাধান।*

---

# 📐 আগে অংকটা — তোমার আসলে কত লাগবে

```
১২ inbox × ১৫ email/দিন × ২০ sending day  =  ৩,৬০০ email/মাস
৩-email সিকোয়েন্স                          =  ১,২০০ contact
৪-email সিকোয়েন্স                          =    ৯০০ contact

১৫ inbox হলে  →  ৪,৫০০ email  →  ১,১০০–১,৫০০ contact
```

**তোমার "১,০০০–২,০০০" সংখ্যাটা একদম সঠিক।** মাসে ~১,২০০ verified contact = লক্ষ্য।

---

# 🔴 তোমার পুরনো পদ্ধতিতে ঠিক একটা জিনিস মিসিং ছিল

তোমার প্রক্রিয়া:
```
Google Maps → business name
ChatGPT → BBB/অন্য সোর্স থেকে owner-এর নাম
Mailmeteor Email Finder → ইমেইল
verify
```

**এটা মূলগতভাবে ভুল না।** কিন্তু একটা ধাপ নেই — আর সেই ধাপটাই তোমার bounce ও spam তৈরি করেছে:

## 🚨 Catch-all ডোমেইন

```
একটা catch-all ডোমেইন @company.com যেকোনো ঠিকানা "valid" বলে গ্রহণ করে
        ↓
tomjones@company.com  →  ✅ valid
asdfgh@company.com    →  ✅ valid  ← কিন্তু এই লোকটা নেই!
        ↓
Verifier সবুজ বাতি দেখায়
        ↓
তুমি এমন ইনবক্সে ইমেইল পাঠাও যা কেউ কোনোদিন খোলে না
        ↓
শূন্য engagement → domain reputation পতন → স্প্যাম
```

**Email finder + verifier এই ফাঁদটা ধরতে পারে না।** MillionVerifier এগুলোকে `Catch-All` / `Accept-All` / `Unknown` হিসেবে আলাদা করে দেখায়।

## ✅ নিয়ম

```
শুধু "Valid" রাখো।
"Catch-All" / "Accept-All" / "Unknown" — সব বাদ।
সাধারণত ২০–৩৫% বাদ যাবে। যাক।
```

> **এটাই তোমার পুরনো প্রক্রিয়ার একমাত্র বড় গর্ত।** বাকিটা ঠিক ছিল, শুধু ধীর।

---

# ⚙️ নতুন পাইপলাইন — একই যুক্তি, ১০x দ্রুত

## ধাপ ১: কোম্পানি সোর্সিং (দুই স্তর)

```
স্তর A — Ads Library  (মান)
  → দিনে ৩০–৫০টা, A/B গ্রেড
  → এগুলো Dream 100-এর জন্য
  → use ads-library-prospector

স্তর B — Google Maps  (পরিমাণ)
  → "commercial roofing {city}" × ৪০টা US metro
  → প্রতি শহরে ৩০–৫০টা কোম্পানি = ১,২০০–২,০০০
  → এগুলো automated ক্যাম্পেইনের জন্য
```

**Google Maps স্ক্র্যাপ করার সস্তা উপায়:**
| টুল | খরচ |
|---|---|
| **Apify Google Maps Scraper** — free tier মাসে $5 credit | ~৫০০–১,০০০ result ফ্রি |
| ম্যানুয়াল কপি + Claude Code দিয়ে পার্স | $0, কিন্তু ধীর |

## ধাপ ২: Decision maker-এর নাম (Claude Code দিয়ে bulk)

তোমার ChatGPT+BBB পদ্ধতি কাজ করে, কিন্তু একটা একটা করে। **Claude Code একসাথে ১০০টা করতে পারে:**

```
use list-builder: এই CSV-র প্রতিটা website-এ যাও।
/about /team /our-team /contact /leadership পেজ খোঁজো।
Owner / President / CEO / GM-এর পুরো নাম বের করো।
না পেলে "NOT_FOUND" লেখো — কখনো নাম অনুমান করবে না।
আউটপুট: company, website, first_name, last_name, title, source_url
```

**পাওয়ার হার:** ওয়েবসাইট থেকে ~৪০–৬০%। বাকিদের জন্য LinkedIn বা BBB।

## ধাপ ৩: ইমেইল খোঁজা — অগ্রাধিকার ক্রমে

```
১. ওয়েবসাইটের contact/about পেজে সরাসরি লেখা ইমেইল   ← সেরা, ১০০% আসল
২. Email finder টুল (Mailmeteor / Prospeo free 75/mo)
৩. Apollo — শুধু যদি বাজেট থাকে (নিচে দেখো)
```

> ⚠️ **কখনো শুধু pattern দিয়ে ইমেইল বানাবে না** (`first.last@domain`)।
> Finder টুল ব্যবহার করা ঠিক আছে — **কিন্তু ধাপ ৪ বাধ্যতামূলক।**

## ধাপ ৪: 🚨 Verify + Catch-all ছাঁকনি (কখনো বাদ দেবে না)

```
MillionVerifier-এ পুরো লিস্ট আপলোড
        ↓
শুধু "Valid" ডাউনলোড করো
        ↓
Catch-All / Unknown / Accept-All  →  আলাদা ফাইলে রাখো, পাঠাবে না
```

**খরচ:** MillionVerifier ~$২০-এ ২০,০০০ credit। **দুই মাসের জন্য যথেষ্ট।** এটাই একমাত্র ডেটা খরচ যা বাদ দেওয়া যাবে না।

## ধাপ ৫: চূড়ান্ত পরিচ্ছন্নতা

```
☐ Duplicate বাদ (ইমেইল ও ডোমেইন — দুটোতেই)
☐ Role email আলাদা করো (info@ office@ sales@) → কম ভলিউমে আলাদা ক্যাম্পেইন
☐ first_name Title Case করো ("MIKE" → "Mike")
☐ first_name-এ কোম্পানির নাম থাকলে flag করো
☐ Franchise/marketplace বাদ (Angi, Networx, HomeAdvisor)
```

---

# 💰 ডেটার খরচ — তিনটা পথ

| পথ | মাসিক | ১,২০০ লিড পেতে |
|---|---|---|
| **A. ম্যানুয়াল + AI** ⭐ | **$0** + verify $২০ | তোমার ~৮ ঘণ্টা/সপ্তাহ |
| B. Apify + AI | ~$৫–১০ | ~৪ ঘণ্টা/সপ্তাহ |
| C. Apollo Basic | **$৪৯–৫৯** | ~১ ঘণ্টা/সপ্তাহ, ১,০০০ export credit |

> ⚠️ **Apollo-র ফ্রি প্ল্যান ২০২৫-এর শেষে বদলে গেছে** — এখন মাসে ১০,০০০ না, **১০০ email credit**, আর export-এ **একবারে ২৫টা রেকর্ড**। **ফ্রি Apollo দিয়ে ১,২০০ লিড হবে না।**

### 🎯 আমার সুপারিশ: **পথ A, মাস ১-এ**

**কারণ তোমার সময় আছে, টাকা নেই।** $49 × ২ মাস = $98 — ওটাই তোমার নিরাপত্তা মার্জিন।
প্রথম ক্লায়েন্টের $350 এলে Apollo Basic-এ যাবে।

---

# 📅 প্রথম ১,২০০ লিড বানানোর সময়সূচি

```
Day 3   ৫টা metro × ৪০ কোম্পানি   = ২০০   (Google Maps)
Day 4   ৫টা metro                  = ৪০০
Day 5   ৫টা metro                  = ৬০০
Day 6   নাম বের করা (Claude bulk)   → ৬০০-এর মধ্যে ~৩৫০ নাম
Day 7   ইমেইল খোঁজা + verify        → ~২৫০ Valid
─────────────────────────────────────────────────
সপ্তাহ ১ শেষে: ~২৫০ verified   ← Day 15-এর লঞ্চের জন্য যথেষ্ট
সপ্তাহ ২–৩: আরো ৯০০ যোগ করো   → মোট ১,২০০
```

**তোমার automated ক্যাম্পেইন Day 15-এ শুরু হবে, দিনে ৬০টা দিয়ে।**
**তাই Day 15-এ ২৫০ লিডই যথেষ্ট। ১,২০০ লাগবে Day 30-এ।** একসাথে সব বানানোর দরকার নেই।

---

# 🎯 ICP — আকারের ব্যান্ড শক্ত করা হলো

তোমার প্রশ্নটা ঠিক ছিল: বড় কোম্পানিতে অনেক decision maker। **সমাধান নিশ বদলানো না — আকার ছোট করা।**

```
✅ ১০–৫০ কর্মী        ← মিষ্টি জায়গা
   · Owner নিজের ইমেইল নিজে পড়ে
   · একজনই সিদ্ধান্ত নেয়
   · $350/mo তার নিজের কার্ডের সিদ্ধান্ত, কমিটির না
   · $30k–500k ডিল সাইজ, তাই $300/meeting কিছুই না

⚠️ ৫০–৭৫ কর্মী        সীমারেখা — marketing manager আসতে শুরু করে

❌ ৭৫+ কর্মী          বাদ
   · Marketing director / procurement / কমিটি
   · Gatekeeper
   · তোমার আশঙ্কা এখানে সত্যি
```

**একটা জিনিস মনে রাখো:** কমিটির সমস্যা $5,000/mo রিটেইনারে আসে। **$350/mo-তে আসে না।** ২৫ জনের roofing কোম্পানির মালিক $350 নিজেই সিদ্ধান্ত নেয় — সেটার জন্য মিটিং লাগে না।

---

# 🔀 আর একটা নিশে আটকে থাকবে না — ৪টা সমান্তরালে

তোমার ১,২০০ লিড এমনিতেই একাধিক নিশ থেকে আসবে। **একই যুক্তি (বড় geo TAM · high ticket · B2B বায়ার · owner-operated):**

| নিশ | ক্লায়েন্টের বায়ার | কেন |
|---|---|---|
| **Commercial roofing** | Property manager, facility director | Fazio-র নাম-ধরা তালিকায় |
| **Commercial HVAC / mechanical** | Facility manager, building engineer | Service contract = recurring |
| **Restoration (water/fire, commercial)** | Property manager, insurance adjuster | জরুরি, উচ্চ মার্জিন |
| **Commercial paving / striping** | Property manager, HOA, retail chain | মৌসুমি কিন্তু বড় টিকিট |

**প্রতিটায় ৩০০ করে লিড।** ৪ সপ্তাহ পর `campaign-analyst` বলবে কোনটা সাড়া দিচ্ছে → তখন সেটায় ঝুঁকবে।

> **এটা নিশ বদলানো না — এটা নিশ টেস্ট করা।** Fazio: *"pick 10 to 20 different niches."*

---

# 📌 এক পাতায়

```
টার্গেট      : মাসে ~১,২০০ verified contact
সোর্স        : Ads Library (মান, ৩০-৫০/দিন) + Google Maps (পরিমাণ, ৪০ metro)
নাম          : Claude Code bulk → website /about /team → না পেলে NOT_FOUND
ইমেইল        : ১) site contact page  ২) finder tool  ৩) Apollo (টাকা থাকলে)
🚨 ছাঁকনি    : MillionVerifier → শুধু "Valid"। Catch-all সব বাদ।
ICP          : ১০–৫০ কর্মী, owner-operated। ৭৫+ বাদ।
নিশ          : ৪টা সমান্তরালে, ৩০০ করে। ৪ সপ্তাহ পর ডেটা সিদ্ধান্ত নেবে।
মাস ১ ডেটা খরচ : $২০ (শুধু verification)
```
