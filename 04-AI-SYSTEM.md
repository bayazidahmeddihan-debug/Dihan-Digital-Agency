# ০৪ — AI-Assisted Agency: আসলে কী বানাবে

---

## প্রথমেই: তুমি যা ভাবছো তা করো না

তোমার প্রশ্ন ছিল *"এজেন্ট তৈরি করবো নাকি কীভাবে কী করবো?"*

**উত্তর: এখন n8n/Make এ "AI agent" বানাবে না।**

কারণ:
- বিগিনাররা ৩ সপ্তাহ automation বানাতে গিয়ে ০ ইমেইল পাঠায় — এটা productive procrastination
- Automation বানানোর আগে জানতে হয় process টা কী। তোমার এখনো process নেই
- **প্রথম ২ ক্লায়েন্ট পর্যন্ত AI = তোমার assistant, তোমার robot না**

**আসল কথা:** Daniel Fazio এর "AI Assisted Agency" মডেলের মূল কথাও এটাই — AI হচ্ছে **fulfillment accelerator**, প্রোডাক্ট না। তুমি প্রমাণিত মার্কেটিং সার্ভিস বিক্রি করো যা ব্যবসাগুলো এমনিতেই কেনে, আর AI দিয়ে সেটা ১ জনে ডেলিভার করো।

---

## যা আসলে বানাবে: Claude Code = তোমার এজেন্সির অপারেটিং সিস্টেম

তুমি এখনই Claude Code ব্যবহার করছো। এই ফোল্ডারটাই তোমার এজেন্সি।

```
Dihan Digital Agency/
├── CLAUDE.md              ← Claude প্রতিবার এটা পড়ে (তোমার business context)
├── .claude/agents/        ← ৬টা specialist agent
│   ├── offer-strategist.md
│   ├── list-builder.md
│   ├── personalizer.md
│   ├── reply-handler.md
│   ├── campaign-analyst.md
│   └── client-reporter.md
├── 01-STRATEGY.md
├── 02-INFRASTRUCTURE.md
├── 03-SCRIPTS.md
├── 05-90-DAY-PLAN.md
├── 06-SCOREBOARD.md
└── clients/
    └── [client-name]/
        ├── brief.md
        ├── leads.csv
        ├── copy.md
        └── weekly-reports/
```

**এই ফাইলগুলো আমি বানিয়ে দিয়েছি।** Claude Code এই ফোল্ডারে খুললে সব context পেয়ে যাবে।

---

## ৬টা এজেন্ট — প্রতিটা কী করে

### ১. `offer-strategist`
তোমার offer, ICP, positioning নিয়ে চ্যালেঞ্জ করে। Yes-man না — তোমার অফারের ফুটো খুঁজে বের করে।
**কখন:** offer বদলানোর আগে, নতুন নিশ টেস্ট করার আগে
```
> use offer-strategist: আমার $250/appointment অফারটা commercial roofers
  এর জন্য টেস্ট করো। কোন objection গুলো আসবে?
```

### ২. `list-builder`
ICP ঠিক করে, search query বানায়, raw list পরিষ্কার করে, খারাপ লিড বাদ দেয়।
**কখন:** প্রতি সপ্তাহে, নতুন লিড লিস্ট নিয়ে
```
> use list-builder: এই Apollo export টা (leads-raw.csv) পরিষ্কার করো।
  আমার ICP: US commercial roofing, 10-200 employees, Owner/President title
```

### ৩. `personalizer` ⭐ (সবচেয়ে গুরুত্বপূর্ণ)
প্রতিটা প্রসপেক্টের ওয়েবসাইট পড়ে একটা সত্যিকারের personalized লাইন লেখে। **এটাই তোমার ৯০% competitor থেকে আলাদা করে।**
**কখন:** প্রতিটা ক্যাম্পেইন লঞ্চের আগে
```
> use personalizer: এই ২০০টা কোম্পানির ওয়েবসাইট থেকে প্রতিটার জন্য
  একটা {{specific_thing}} লাইন লেখো, ১২ শব্দের বেশি না
```

### ৪. `reply-handler` ⭐⭐ (তোমার ইংরেজি সমস্যার সমাধান)
যেকোনো reply এর জন্য নিখুঁত, native-sounding উত্তর ড্রাফট করে। তোমার টোন ধরে রাখে।
**কখন:** প্রতিটা reply এর পর — দিনে ১০-২০ বার
```
> use reply-handler: এই reply টা এসেছে: "Sounds interesting but we tried
  something like this before and it didn't work." উত্তর ড্রাফট করো
```

### ৫. `campaign-analyst`
Instantly/Smartlead এর CSV export বিশ্লেষণ করে বলে কী কাজ করছে, কী না, পরের সপ্তাহে কী বদলাতে হবে।
**কখন:** প্রতি শুক্রবার
```
> use campaign-analyst: campaign-export.csv দেখো। Reply rate কম কেন?
  পরের সপ্তাহের জন্য ৩টা পরিবর্তন বলো
```

### ৬. `client-reporter`
ক্লায়েন্টের সাপ্তাহিক রিপোর্ট লেখে — professional, US-English, ১০ মিনিটের কাজ ১ মিনিটে।
**কখন:** প্রতি শুক্রবার, প্রতি ক্লায়েন্টের জন্য
```
> use client-reporter: ABC Roofing এর week 3 রিপোর্ট বানাও।
  Data: 780 sent, 22 replies, 5 positive, 2 meetings booked
```

---

## দৈনিক AI ওয়ার্কফ্লো (তোমার আসল দিনটা কেমন হবে)

```
সকাল ৯:০০ – ৯:৩০   → Inbox চেক। প্রতিটা reply → reply-handler → পাঠাও
                       (এটাই দিনের সবচেয়ে দামি ৩০ মিনিট)

৯:৩০ – ১০:৩০       → list-builder + personalizer দিয়ে আগামীকালের
                       ২০০ লিড প্রস্তুত করো

১০:৩০ – ১১:৩০      → LinkedIn: ২০ connection + ১০ conversation
                       (reply-handler এখানেও ব্যবহার করো)

১১:৩০ – ১২:০০      → ইংরেজি speaking practice (Claude voice mode)
                       রোজ। ব্যতিক্রম নেই।

বিকাল               → Positive reply থাকলে: লিস্ট বানাও + Loom রেকর্ড করো
                       (এটা সবকিছুর আগে অগ্রাধিকার পায়)

সন্ধ্যা ৬:০০       → 06-SCOREBOARD.md এ নাম্বার লেখো। ৫ মিনিট।

শুক্রবার            → campaign-analyst + client-reporter চালাও
```

---

## কখন automation বানাবে (ট্রিগার পয়েন্ট)

| ট্রিগার | তখন বানাও |
|---|---|
| ২য় ক্লায়েন্ট সাইন করলে | Google Sheets → Instantly auto-push |
| ৩য় ক্লায়েন্ট | Reply classification + auto-draft (n8n/Make) |
| ৫ম ক্লায়েন্ট | Full client reporting automation |
| $১০k/mo | VA hire করো, তখন automation না, মানুষ |

**এর আগে automation বানানো = নিজেকে ধোঁকা দেওয়া।**

---

## ⚠️ AI দিয়ে যা কখনো করবে না

```
❌ AI দিয়ে জেনেরিক ইমেইল লিখে ১০,০০০ জনকে পাঠানো
   → এটাই ২০২৬ এ spam ফোল্ডারে যাওয়ার প্রধান কারণ

❌ AI-generated fake case study / fake testimonial
   → ধরা পড়লে ব্যবসা শেষ

❌ ক্লায়েন্টের ইমেইল AI কে auto-send করতে দেওয়া
   → সবসময় তুমি পড়ে তারপর পাঠাবে

❌ AI কে "কী করব" জিজ্ঞেস করে করে দিন পার করা
   → AI execution accelerate করে, decision না
```

---

## Daniel Fazio মডেল থেকে আসল শিক্ষা

তার $৩,০০০ প্রোগ্রামের core structure ৬ ধাপ। তুমি এটা **ফ্রিতে** এই ফোল্ডার দিয়ে করছো:

| Fazio এর ধাপ | তোমার ফাইল |
|---|---|
| ১. Offer selection | `01-STRATEGY.md` + `offer-strategist` |
| ২. Business setup | `01-STRATEGY.md` (pricing, positioning) |
| ৩. Fulfillment + AI | `02-INFRASTRUCTURE.md` + সব agent |
| ৪. Client acquisition | `03-SCRIPTS.md` + `05-90-DAY-PLAN.md` |
| ৫. Sales & closing | `03-SCRIPTS.md` (call-less close) |
| ৬. Retention & growth | `client-reporter` + weekly reports |

**তার কোর্স কেনার দরকার নেই এখন।** তার ফ্রি কনটেন্ট (X/Twitter `@coldemailwizard`, YouTube) দেখো — সেখানেই ৮০% আছে। কোর্সের আসল ভ্যালু হলো coaching ও community, যেটা $৩,০০০ এর জিনিস। **প্রথম $৩,০০০ আয় করার পর ভাবো — আগে না।**

---

**পরের ফাইল:** [05-90-DAY-PLAN.md](05-90-DAY-PLAN.md)
