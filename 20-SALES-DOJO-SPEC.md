# ২০ — Sales Dojo: স্পেক (বানানোর আগে সম্মতির জন্য)

*তারিখ: ৭ অক্টোবর ২০২৬। এই ফাইলটা বলে কী বানানো হবে, কেন, আর কীভাবে বুঝব যে কাজ করছে। পরে app বানানোর সময়ও এটাই নকশা।*

---

## ১. সমস্যা আর লক্ষ্য

**সমস্যা:** ৫-৬টা positive reply এসেছে, মিটিং হয়েছে ০টা। প্রতিটা ডিল মরেছে reply আসার পরে (`05_DEALS.md`)। শুধু ইমেইলে কথা চালিয়ে ডিল আগাচ্ছে না।

**সিদ্ধান্ত (Dihan-এর, ৭ অক্টোবর):** async-only নিয়ম শেষ। এখন থেকে reply দিলে ফোন, তারপর মিটিং, আর মিটিংয়েই ক্লোজ। কম আউটরিচের এই সময়টা sales skill বানাতে ব্যবহার হবে।

**কীভাবে বুঝব কাজ করছে:**

| কবে | কী হলে সফল |
|---|---|
| দিন ৩-৪ | Survival kit আর phone opener roleplay-তে পাস |
| দিন ১৪-এর মধ্যে | প্রথম আসল ফোন কল, যে reply দিয়েছিল তাকে |
| দিন ৩০-এর মধ্যে | প্রথম আসল মিটিং হয়েছে |
| সবসময় | সপ্তাহে কয়টা কল, কয়টা মিটিং বুক, কয়টা হয়েছে, কয়টা ক্লোজ, এই চারটা সংখ্যা লেখা হচ্ছে |

---

## ২. কী কী ফাইল তৈরি হবে

| ফাইল | কী থাকবে |
|---|---|
| `20-SALES-DOJO.md` | মূল ফাইল। বাংলায় ব্যাখ্যা, মুখে বলার লাইন সহজ English-এ |
| `20-ROLEPLAY-PROMPT.md` | ChatGPT আর Gemini-র জন্য কপি-পেস্ট prompt |
| `20-PRACTICE-TRACKER.csv` | প্রতিটা drill-এর ID, লক্ষ্য, পাসের নিয়ম। এখন Google Sheet-এ import করবে, পরে এটাই app-এর ডেটা |

**পুরনো ফাইলে যা বদলাবে:**
- `15-SALES-PLAYBOOK.md`, `17-CALL-PRACTICE-7-DAYS.md`, `17-ASTRA-SALES-PROMPT.md`, `19-OBJECTION-CLOSE-PAYMENT.md`, `19-OBJECTION-SIMPLE.md`: মোছা হবে না। শুধু মাথায় এক লাইন: "এটা পুরনো, এখন `20-SALES-DOJO.md` দেখো।"
- `CLAUDE.md` আর `01_CONSTRAINTS.md`: "No live English calls / সব closing async" লাইন বদলে নতুন সিদ্ধান্ত লেখা হবে।
- `INBOX.md`: "সম্পন্ন"-এ এক লাইন।

---

## ৩. মূল ফাইলের কাঠামো (`20-SALES-DOJO.md`)

প্রতিটা অংশে drill আছে। প্রতিটা drill-এর একটা ID (যেমন `P-03`), যাতে tracker আর পরে app সেটা গুনতে পারে।

| অংশ | বিষয় | Drill ID |
|---|---|---|
| ০ | মূল মনস্তত্ত্ব, এক পাতা: roofer কী ভয় পায়, কী চায়, তুমি কোন ভঙ্গিতে কথা বলবে | — |
| ১ | **চ্যাট** (ইমেইল/LinkedIn): reply থেকে কল বা মিটিং বুক করা, আর দরকার হলে চ্যাটেই ক্লোজ | `C-01`… |
| ২ | **ফোন**: যে reply দিয়েছে তাকে কল করে মিটিং বুক। প্রথম ১০ সেকেন্ড, "কে বলছেন?", voicemail, সময় ঠিক করা, কল শেষ করা। ছোট একটা অংশ পুরো ঠান্ডা কলের জন্য | `P-01`… |
| ৩ | **মিটিং**, মিনিট ধরে ধরে: শুরু, অনুমতি, প্রশ্ন, ব্যথা, screen share-এ building list, অফার, দাম, চুপ থাকা, objection, ক্লোজ, payment, আর কী বলে কল কাটবে | `M-01`… |
| ৪ | **Survival kit**: না বুঝলে, দ্রুত বললে, মাথা ফাঁকা হলে, উত্তর না জানলে, কল কেটে গেলে | `S-01`… |
| ৫ | **Industry পাতা**: roof-এর ধরন, roofer কী কী সার্ভিস বেচে, কীভাবে কাজ পায়, কীভাবে ক্লোজ করে, ৫০টার মতো শব্দ, আর ২৫টা "পরীক্ষার প্রশ্ন" যা roofer তোমাকে করতে পারে | `I-01`… |
| ৬ | **৫০টা সহজ business phrase**, পরিস্থিতি অনুযায়ী ভাগ করা | `E-01`… |
| ৭ | **Practice system**: রোজকার রুটিন, লেভেল, পাসের নিয়ম, কবে মাঠে নামবে | — |

নিশ বদলালে শুধু অংশ ৫ আর কিছু উদাহরণ বদলাতে হবে। বাকি সব একই থাকবে।

---

## ৪. English লাইনের নিয়ম

ইংরেজি তোমার তৃতীয় ভাষা, তাই প্রতিটা মুখে বলার লাইন:

1. বেশিরভাগ বাক্য ৮ শব্দের মধ্যে, কোনোটাই ১২-র বেশি না।
2. সাধারণ শব্দ। কঠিন উচ্চারণের লম্বা শব্দ বাদ।
3. এক লাইনে একটা কথা।
4. গুরুত্বপূর্ণ লাইনের পাশে একটা **আরো ছোট সংস্করণ**, চাপের মুহূর্তের জন্য।
5. প্রতিটা লাইনের নিচে বাংলায়: কখন বলবে আর কেন কাজ করে।
6. Humanizer skill দিয়ে যাচাই, যাতে মানুষের মতো শোনায়। Simple-english skill থেকে নেওয়া হবে ছোট বাক্য আর এক-কথা-এক-লাইন নিয়ম।

লাইনগুলো মুখস্থের জন্য না, বোঝার জন্য। কিন্তু Survival kit আর প্রথম ১০ সেকেন্ডের লাইন হুবহু মুখস্থ থাকবে, কারণ চাপের সময় মাথা কাজ করে না।

---

## ৫. Practice system (app-এর মূল যুক্তি)

**তিন ধরনের rep:**

| ধরন | কী | ওজন |
|---|---|---|
| জোরে বলা | লাইনটা মুখে বলা, ফোনে রেকর্ড করে শোনা | ১ |
| Roleplay | AI prospect-এর সাথে voice mode-এ | ১ |
| আসল | আসল কল বা মিটিং | ৫ |

**পাসের নিয়ম:** একটা drill পাস হবে যখন roleplay-তে স্ক্রিপ্ট না দেখে ঠিকভাবে করতে পারবে, **৩টা আলাদা দিনে পরপর**। শুধু সংখ্যা গুনে রেডি হওয়া যায় না।

**লেভেল:**

| লেভেল | কী পাস করতে হবে | তারপর যা খুলবে |
|---|---|---|
| ১ | Survival kit + phone opener | আসল ফোন কল শুরু |
| ২ | পুরো ফোন কল, মিটিং বুক পর্যন্ত | — |
| ৩ | মিটিংয়ের প্রশ্ন আর ব্যথা | — |
| ৪ | Objection (প্রথমে টপ ১০) | — |
| ৫ | পুরো মিটিং, শুরু থেকে কল কাটা পর্যন্ত | আসল মিটিং নেওয়া |

প্রতিটা drill-এর লক্ষ্য সংখ্যা বসবে উৎস থেকে। মেন্টররা practice বা reps নিয়ে যেখানে সংখ্যা দিয়েছেন সেটা উদ্ধৃতিসহ থাকবে। যেখানে কেউ সংখ্যা দেননি, সেখানে আমার অনুমান, আর সেটা "অনুমান" লিখে চিহ্নিত থাকবে।

**রোজ:** পুরো দিন ২৫-৩০ মিনিট। খারাপ দিনে **ন্যূনতম ১০ মিনিট** (একটা roleplay)। শূন্য দিন হবে না, কারণ আগের দুইবার থামার শুরু হয়েছিল শূন্য দিন থেকে।

**আসল কল রেকর্ড:** নিজের শেখার জন্য কল রেকর্ড করতে চাইলে শুরুতেই অনুমতি চাইবে। কিছু US state-এ দুই পক্ষের সম্মতি লাগে। এক লাইনের অনুমতি-বাক্য ফাইলে থাকবে।

---

## ৬. Roleplay prompt-এর নকশা

তোমার তিনটা অভিযোগ, আর প্রতিটার সমাধান:

| অভিযোগ | prompt-এর নিয়ম |
|---|---|
| ছোট ভুল ধরে, লাইন বদলে দিতে চায় | কল চলাকালীন grammar বা শব্দ নিয়ে কোনো মন্তব্য নয়। মানে বুঝলেই উত্তর দেবে। না বুঝলে আসল মানুষের মতো বলবে "Sorry, what?" |
| আপত্তি খুব কম দেয় | লেভেল অনুযায়ী আপত্তি: সহজে ২-৩টা, মাঝারিতে ৪-৫টা, কঠিনে ৬টা বা তার বেশি। তালিকার বাইরেও বানিয়ে প্রশ্ন করবে |
| শুধু ডিল ক্লোজ করতে চায়, সবকিছুতে হ্যাঁ বলে | প্রতিটা উত্তরের পর অন্তত একটা পাল্টা বা ফাঁদ-প্রশ্ন। তুমি নিজে ক্লোজ না চাইলে সে কখনো রাজি হবে না। না চাইলে বলবে "Just send me something" আর কল শেষ, যেমন আসল জীবনে হয় |

**আরো:**
- একবার paste করলেই চলবে, অথবা ChatGPT-এর Custom GPT বা Gemini-র Gem-এ সেভ করে রাখবে।
- প্রতি session-এর শুরুতে এক লাইনে মোড ঠিক করবে, যেমন: `CALL, LEVEL 2`। মোড তিনটা: CHAT, CALL, MEETING।
- ৬-৮টা আলাদা roofer চরিত্র, প্রত্যেকের লুকানো ব্যথা আর লুকানো আপত্তি। প্রতিবার আলাদা।
- কল চলাকালীন আটকে গেলে `HINT` বললে বাংলায় এক লাইনের ইঙ্গিত দেবে, তারপর আবার চরিত্রে ফিরবে।
- Voice mode-এ prospect-এর প্রতিটা উত্তর ১-৩ বাক্যের মধ্যে।
- শেষে feedback শুধু বাংলায়: স্কোর, সর্বোচ্চ ২টা ভুল, আর পরের বার বলার জন্য ১টা লাইন। Tracker-এ বসানোর মতো ফরম্যাটে।

---

## ৭. কল করার ব্যবস্থা (যাচাই, ৭ অক্টোবর ২০২৬)

| অপশন | খরচ | ভালো | সমস্যা |
|---|---|---|---|
| **Quo** (আগের নাম OpenPhone), Starter | $১৯/মাস (বছরে দিলে $১৫/মাস) | US নম্বর, US/Canada-তে আনলিমিটেড কল, ফোন আর কম্পিউটারে app, বিদেশ থেকে খোলা যায় বলে তাদের দাবি | মাসিক খরচ বেশি |
| **Zadarma** | নম্বর $২-৩/মাস থেকে, কল প্রতি মিনিটে | সবচেয়ে সস্তা | যাচাইয়ে কী কী কাগজ লাগে নিশ্চিত হতে পারিনি। US নেটওয়ার্কে কলগুলো "Spam Likely" দেখাবে কিনা, অজানা |
| Google Voice | — | — | বাংলাদেশ থেকে ব্যক্তিগত ব্যবহারের জন্য পাওয়া যায় না |

**দুটো জরুরি কথা:**
1. **শুধু কল, SMS না।** US নম্বর থেকে টেক্সট পাঠাতে carrier registration লাগে। তোমার US EIN নেই, এই সমস্যাতেই আগের MCTB অফার মরেছিল (`00-POSTMORTEM.md`)।
2. **"Spam Likely"।** নতুন VoIP নম্বর থেকে কল গেলে US ফোনে "Spam Likely" দেখাতে পারে। যে provider নেবে, তাকে জিজ্ঞেস করবে তাদের কলে STIR/SHAKEN "A" attestation আছে কিনা।

**সুপারিশ:** Quo-র free trial দিয়ে শুরু। আগে নিজের বা কোনো বন্ধুর US নম্বরে টেস্ট কল দিয়ে দেখবে নম্বর কীভাবে দেখায়। কেনা হবে লেভেল ১ পাস করার পরে, যখন কল করার লোক তৈরি। তার আগে টাকা খরচ না।

**কল করার সময়:** US-এ এখন daylight time চলছে। Central time সকাল ৭টা = বাংলাদেশে সন্ধ্যা ৬টা। ১ নভেম্বর থেকে US ঘড়ি এক ঘণ্টা পেছাবে, তখন সন্ধ্যা ৭টা।

উৎস: [Quo pricing guide (ringly.io)](https://www.ringly.io/blog/openphone-pricing) · [Quo pricing (usecarly.com)](https://www.usecarly.com/blog/quo-pricing/) · [Quo: US number from abroad](https://www.quo.com/blog/us-phone-number-in-australia/) · [Zadarma US numbers](https://zadarma.com/en/tariffs/numbers/united_states) · [Zadarma pricing (krispcall)](https://krispcall.com/general/zadarma-pricing/) · [Google Voice supported countries](https://knowledge.workspace.google.com/admin/voice/google-voice-and-sip-link-supported-countries?hl=bn) · [STIR/SHAKEN and Spam Likely (ringboost)](https://ringboost.com/blog/how-to-remove-spam-likely-label) · [STIR/SHAKEN attestation (zonitel)](https://zonitel.com/glossary/stir-shaken)

---

## ৮. উৎস

**পড়া হচ্ছে (sales-এর সাথে সরাসরি সম্পর্কিত):**
- **বই:** Never Split the Difference, Pitch Anything, Way of the Wolf, How to Sell Anything to Anybody, Exactly What to Say, 100 Ways to Say It, How to Win Friends, Influence, Pre-suasion, Getting to Yes, Negotiation Genius, New Sales Simplified, The Mom Test, What Every Body Is Saying, Sell Like Crazy on WhatsApp, Sell Like Crazy (sales অংশ), $100M Leads (outreach অংশ), $100M Money Models (sales অংশ)।
- **ট্রান্সক্রিপ্ট:** ২৭টা পুরনো sales ট্রান্সক্রিপ্ট (Hormozi, Saad, cold calling, objection, closing), আর নতুনগুলোর মধ্যে যেগুলো ক্লায়েন্ট সাইন করা নিয়ে: Fazio Part 2, $18k deal close, case study ছাড়া বিক্রি, ৩০০ agency owner, lead gen agency case study।
- **Industry:** `13-EXPERT-KNOWLEDGE.md` + ওয়েব রিসার্চ (NRCA, manufacturer, trade media), প্রতিটা সংখ্যার উৎসসহ।

**বাদ, কারণ বিষয় মুখে বিক্রি করা না:**
- লেখা আর copywriting: On Writing, Steal Like an Artist, Cashvertising, Scientific Advertising, Ultimate Sales Letter
- funnel আর offer: DotCom Secrets, Expert Secrets, $100M Offers, Book Yourself Solid, VSL আর offer নিয়ে ট্রান্সক্রিপ্ট
- sales টিম চালানো আর cold email process: Predictable Revenue, Sales Acceleration Formula
- অন্য বিষয়: The Secret, You Become What You Think, Ready Fire Aim, Modern Wisdom Reading List, Predictably Irrational, Art of Reading People, Justice

`Yes! 50 Ways` ফাইলটা খালি (৩ byte)। `pdf24_convertPdfTo.zip`-এর ৩৯টা ফাইলই রিপোতে আগে থেকে একই নামে আছে।

---

## ৯. এই কাজে যা থাকছে না

- App নিজে। এখন tracker হবে Google Sheet। App বানাবে যখন অন্তত ২ সপ্তাহ নিয়মিত Sheet-এ লেখা হয়েছে, কারণ তখন জানা যাবে আসলে কী গুনতে হয়।
- কল করার নম্বর কেনা। লেভেল ১ পাসের পরে।
- নতুন নিশ। অংশ ৫ শুধু commercial roofing।
