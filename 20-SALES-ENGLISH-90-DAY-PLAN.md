# ২০ — Sales English: ৯০ দিনের প্ল্যান + Vocabulary App-এর blueprint
*তৈরি: ৩০ সেপ্টেম্বর ২০২৬ · অবস্থা: **v1 app চালু (৩০ সেপ্টেম্বর)** — https://claude.ai/artifact/LaFdM11tryvytiYthFxydj · source `english/index.html` · উত্তর: Android · ৩০ মিন · "Dihan" · free voice app*

> **লক্ষ্য (তোমার কথায়):** ১৫ দিনে sales script মুখে, ৩০ দিনে client meeting চালিয়ে নেওয়া যায়, ৯০ দিনে confident + clear + নিজে থেকে client handle। যেকোনো সময় client-এর সাথে কথা বলার জন্য ready।

---

## ০. আগে সৎ কথাটা — কী সম্ভব, কী না

**সম্ভব না (৯০ দিনে):** "পুরোপুরি ইংরেজিতে fit" — general fluency। গবেষণা বলছে B1 → B2 যেতে ১৫০–২০০ ঘণ্টা guided practice লাগে। ৯০ দিন × ৪৫ মিনিট = ~৬৮ ঘণ্টা। অংক মেলে না, আর আমি তোমাকে মিথ্যা বলব না।

**সম্ভব (৯০ দিনে, এবং এটাই তোমার আসল দরকার):** **একটা সংকীর্ণ register-এ native-level automaticity** — commercial roofer-এর সাথে ১০–২০ মিনিটের sales conversation, objection, close, payment, আর client onboarding/weekly update। এটা ~৪০০টা chunk + ১২টা flow। এইটুকু ৯০ দিনে **মুখে** আনা যায়, কারণ:

1. **Native speech-এর ৫৫–৮০% হলো prefabricated chunk** (corpus research)। Native-রা শব্দ সাজায় না — তৈরি টুকরো ছুড়ে। তুমি যদি ৪০০ টুকরো automatic করো, ওই ঘরে তুমি native-এর মতোই শোনাবে।
2. **Saad-এর "flows over scripts"** ঠিক এই সমস্যার সমাধান — cognitive load "সঠিক শব্দ" থেকে "সঠিক move"-এ সরে। তোমার repo-তে ১২টা flow আগে থেকেই লেখা আছে।
3. **Doctor posture** (`17-CALL-PRACTICE-7-DAYS.md` Part 0) তোমার দুর্বলতাকে অস্ত্র বানায়: কম শব্দ + ধীর গতি + থামা = উঁচু status। তোমাকে বেশি কথা বলতে শিখতে হবে না। **কম কথা ঠিকভাবে বলতে শিখতে হবে।**

**তাই এই প্ল্যান general English শেখায় না। এটা একটা register শেখায় — যেটা দিয়ে টাকা আসে।**

---

## ১. Repo-র বিশ্লেষণ — তোমার কাছে কী আছে, কী নেই

সব ফাইল পড়া হয়েছে (২৭টা `.md` + ৩০টা YouTube transcript, ~৩.৩ লাখ শব্দ)। ফলাফল:

### যা আছে (এবং ভালো)

| ফাইল | English লাইন | কী |
|---|---|---|
| `17-CALL-PRACTICE-7-DAYS.md` | ~৯০ | পুরো call flow: frame → প্রশ্ন → pain → offer → ১৪ objection → ৬ close। মেন্টর tag সহ (H/V/S/M/K/C) |
| `19-OBJECTION-CLOSE-PAYMENT.md` | ~৭০ | ১০ deal-killer + ৫ silent killer + close + payment + ১০-মিনিটের call script |
| `19-OBJECTION-SIMPLE.md` | ~২০ | ৩-বাক্স মডেল (আসল? কাজ করবে? বাঁচব?) — সবচেয়ে সহজ মানসিক ম্যাপ |
| `15-SALES-PLAYBOOK.md` | ~৬০ | ১০ Law, conversation map, discovery bank, Voss ৫ কৌশল, AAA, role-play prompt, scorecard |
| `03-SCRIPTS.md` + `08-NO-CALL-SYSTEM.md` | ~৩০ | reply templates, Loom script, "hop on a call" ladder, FAQ |
| `13-EXPERT-KNOWLEDGE.md` | ~৪০ | roofing terminology, "বলো / বলবে না" table, magic phrases, tonality-as-word-choice |

**মোট ~৩০০ English লাইন আগে থেকেই লেখা, US-native tone-এ।** Content-এর অভাব নেই।

### যা নেই (এবং এজন্যই ইংরেজি মুখে আসছে না)

1. **এক জায়গায় নেই** — ৬টা ফাইলে ছড়ানো, বাংলা ব্যাখ্যার ভেতরে গাঁথা। খুঁজে পড়া যায়, **drill করা যায় না।**
2. **শব্দ কানে যায়নি** — কোনো audio নেই। পড়া আর বলা আলাদা skill। তুমি ইংরেজি ভালো পড়ো (constraints file), তাই পড়ে মনে হয় "জানি" — কিন্তু মুখে আসে না।
3. **Repetition system নেই** — আজ পড়লে ৭ দিনে ৮০% ভুলে যাবে। Spaced repetition ছাড়া ৪০০ chunk automatic হয় না।
4. **Speaking rep নেই** — `15` §12-এর role-play protocol আছে, কিন্তু `06-SCOREBOARD.md`-এ একটাও role-play লগ নেই। মানে হয়নি।
5. **Recovery phrase নেই** — সবচেয়ে বড় ফাঁক। তুমি আটকে গেলে কী বলবে? ("Say that one more time?", "Let me think about that for a second.") এই ২৫টা লাইনই non-native-এর আসল confidence। **কোনো ফাইলে নেই।**
6. **Client-side English নেই** — client sign করার পর kickoff call, weekly update, খারাপ খবর দেওয়া ("no meetings this week, here's why") — শূন্য।
7. **দুটো conflict:** `17-ASTRA` বলে কলে নাম "Dee", বাকি সব ফাইল "Dihan"। আর `08` বলে "Hope that's okay" বলো, `17-CALL-PRACTICE` বলে বলবে না (ক্ষমা চাওয়া = status পড়ে)। **`17-CALL-PRACTICE` ঠিক** — app-এ ওটাই যাবে।

### Transcript থেকে প্রমাণ — মেন্টররা আসলে কোন chunk বারবার বলে

৩০টা transcript-এ n-gram count চালানো হয়েছে (Hormozi, Miner, Suby, Belfort, Saad, Voss-style)। যেগুলো সবচেয়ে বেশি:

```
"most people..."              ১০০ বার   ← social proof without case study
"got it."                      ৪৮      ← acknowledger
"does that make sense?"        ৪৫      ← check-in (Hormozi-র signature)
"makes sense."                 ৫০      ← agree-then-move
"here's what..."               ৩১      ← transition to plan
"what happens if..."           ৩০      ← consequence question
"it sounds like..."            ৩০      ← Voss label
"which one?"                   ২৬      ← binary choice close
"why is that?"                 ২১      ← dig one layer
"what do you mean?"            ২০      ← mirror/clarify
"let me ask you..."            ১৮      ← permission-to-probe
"worst case / best case"       ৩০      ← Hormozi frame
"at the end of the day"        ২০      ← (BANNED তোমার জন্য — jargon, `17-ASTRA` rule)
```

**Hormozi-র speaking pattern (নিজের কথায়):** *"More space between words, less space between ideas."* ছোট বাক্য (৩য় শ্রেণির পড়ার স্তর), "you/your" দিয়ে শুরু, শেষে period — gavel-এর মতো। কোনো "what do you think?" না — বলে, তারপর থামে। **এটা তোমার জন্য সুসংবাদ: Hormozi-র মতো বলা মানে সহজ শব্দ, ধীরে, থেমে থেমে।** কঠিন ইংরেজি না।

---

## ২. Learning method — গবেষণা যা বলে (আর তোমার জন্য কোনটা)

| Method | প্রমাণ | তোমার প্ল্যানে কোথায় |
|---|---|---|
| **Shadowing** (native audio শুনে সাথে সাথে বলা) | ২০২৫-এর systematic review: ৪৪টা study, fluency-র ৮টা study-র সবগুলোতে positive | প্রতিটা chunk-এ "shadow ×৫" — app-এ auto-loop |
| **Lexical chunks** (শব্দ না, টুকরো শেখা) | chunk-trained learner-রা ৩৪% দ্রুত process করে; cognitive load কমে | পুরো deck chunk-based, single word একটাও না |
| **4/3/2 technique** (Paul Nation — একই কথা ৪ মিনিটে, তারপর ৩, তারপর ২) | speed বাড়ে, hesitation কমে, grammar error কমে, automaticity তৈরি হয় | pitch ও pain-articulation-এ সপ্তাহে ৩ দিন |
| **Spaced repetition** (FSRS, ৯০% retention) | ১৫–৩০ মিনিট/দিন-এ retention ধরে রাখে, SM-2-র চেয়ে ২০–৩০% কম review | app-এর "Today" queue |
| **Task repetition + self-assessment** | 4/3/2 + self-scoring একসাথে দিলে fluency gain বেশি | `15` §13 scorecard app-এ built-in |
| **Buying-time phrases** | non-native-দের জন্য "সঠিক function-এর শব্দ" anxiety কমায়, speak-up বাড়ায় | Module 4 — recovery phrases, Day 1 থেকে |

**যা করব না:** grammar কোর্স, general vocabulary app (Duolingo-type), IELTS material, movies দেখা। এগুলো "productive procrastination" — `01_CONSTRAINTS.md` তোমার failure mode হিসেবে ঠিক এটাই লিখেছে।

---

## ৩. Deck — ১২টা module, ~৪০০ chunk

প্রতিটা chunk-এর ৬টা অংশ থাকবে: **English line** · **বাংলা মানে** · **The move** (কেন বলছো — Hormozi: "don't memorize, understand") · **Mentor tag** · **Audio** (US voice) · **কখন বলবে** (flow-এর কোন ধাপে)।

| # | Module | ~chunk | উৎস | উদাহরণ |
|---|---|---|---|---|
| 1 | **Open & frame** — permission, English line, takeaway | ২৫ | `17-CP` Part 1, `19` Part 5 | "If I go quiet, I'm thinking. Not lost." |
| 2 | **Discovery questions** — NEPQ সিঁড়ি, Voss calibrated | ৪০ | `17-CP` Part 2, `15` §2 | "When it swings — how slow does it get?" |
| 3 | **Listening & acknowledgers** — labels, mirrors, "got it" | ৩৫ | `15` §3, transcripts | "Pretty busy right now?" (mirror) |
| 4 | **Recovery & buying time** ⭐ নতুন | ২৫ | web research + native usage | "Say that one more time?" · "Let me make sure I've got this." · "Give me a second." |
| 5 | **Pain articulation** — Hormozi | ২০ | `17-CP` Part 3 | "Great margins. Zero control." |
| 6 | **Offer & price** — locked numbers, anchor, silence | ২৫ | `17-CP` Part 4, `03` | "$350 a month covers what I have to buy. That's my cost. Not my profit." |
| 7 | **Objections — ৩ বাক্স** (আসল? কাজ করবে? বাঁচব?) | ৬০ | `19-SIMPLE`, `19` Part 1–2, `17-CP` Part 5 | "I've never watched you sell." |
| 8 | **Closes & next step** | ২৫ | `17-CP` Part 6, `19` Part 3 | "Six. Why not one?" |
| 9 | **Payment & onboarding** | ২০ | `19` Part 4, `03` অংশ ৫ | "Once it clears, I buy your inboxes." |
| 10 | **Industry + numbers** — roofing terms, সংখ্যা উচ্চারণ | ৪০ | `13` terminology | "TPO", "EPDM", "twenty thousand square feet", "three-fifty a month" |
| 11 | **Client meetings (sign করার পর)** ⭐ নতুন | ৩৫ | নতুন লেখা হবে, `03` অংশ ৫ + weekly report | "Here's what happened this week." · "Zero meetings booked. Here's why, and here's the fix." |
| 12 | **Call logistics & US small talk** | ৩০ | নতুন | "Can you hear me okay?" · "You're breaking up a bit." · "Let me share my screen." |
| ❌ | **Never-say list** — Indian/formal English pattern, jargon | ৩০ | `17-ASTRA` LANGUAGE RULE, `13` "বলবে না" | ❌ "kindly" · "revert" · "do the needful" · "sir" · "I am having" · "leverage" · "circle back" · "sorry for my English" |

**Priority core (Day 1–15):** Module 1, 2, 3, 4, 6 + Module 7-এর ১০টা deal-killer = **~১২০ chunk**। বাকি ২৮০ Day 16+।

---

## ৪. ৯০ দিন — ৪ ফেজ, প্রতিটার milestone + kill criteria

**দৈনিক নিয়ম (তোমার নিজের rule 2 অনুযায়ী):** English practice **দিনের send quota শেষ হওয়ার পরে**। Outreach-এর আগে না। খারাপ দিনে floor = ২০ মিনিট (শুধু SRS queue)।

### Phase 1 — Day 1–15: "Script in the mouth" (৩০ মিন/দিন)

```
১০ মিন  SRS queue (app "Today") — নতুন ৮–১০ chunk + review
১০ মিন  Shadowing — আজকের module-এর ১০ লাইন, প্রতিটা ×৫, তারপর record → transcript মিলাও
১০ মিন  Read-aloud — `19` Part 5-এর ১০-মিনিটের call script, প্রতিদিন পুরোটা জোরে, stopwatch-এ
```

| দিন | Module | দৈনিক লক্ষ্য |
|---|---|---|
| 1–3 | 1 + 4 | Opening ৪০ সেকেন্ড না দেখে বলা · ১০টা recovery phrase মুখস্থ |
| 4–7 | 2 + 3 | ৮টা discovery প্রশ্ন + ৮টা acknowledger — প্রশ্ন → চুপ → mirror |
| 8–11 | 6 + 10 | দাম বলা → ১০ গোনা → চুপ · সব সংখ্যা native-এর মতো ("three-fifty", "twenty-K") |
| 12–15 | 7 (১০ deal-killer) | প্রতিটা objection শুনে ৩ সেকেন্ডে "এটা বাক্স ১/২/৩?" বলা, তারপর লাইন |

**🎯 Day 15 milestone (pass/fail):**
- `19` Part 5-এর ১০-মিনিট script **১২ মিনিটের মধ্যে, ৩টার কম ঠোকরে** জোরে পড়া — রেকর্ড করে রাখা
- ১০টা deal-killer objection-এর প্রতিটায় **বাক্স চেনা + একটা লাইন** না দেখে
- SRS: ১২০ chunk-এর ৮০% "Good" বা "Easy"

**Kill/adjust:** Day 15 fail → deck ১২০ থেকে **৬০ core**-এ কাটো, Day 22-এ আবার test। ফেজ পিছাবে, প্ল্যান বদলাবে না।

### Phase 2 — Day 16–30: "Flows, not scripts" (৪০ মিন/দিন)

```
১০ মিন  SRS queue (নতুন module 5, 7-বাকি, 8)
১০ মিন  4/3/2 drill — pitch (Proof→Promise→Plan) বা pain-articulation: ৪ মিনিট → ৩ → ২, রেকর্ড
১৫ মিন  AI role-play — ChatGPT/Claude voice mode, `15` §12-এর prompt (app থেকে এক ট্যাপে copy)
 ৫ মিন  Scorecard (`15` §13) app-এ লগ — ৪টা ১–১০, মোট /৪০
```

| দিন | ফোকাস |
|---|---|
| 16–20 | Open → Discovery → Label পর্যন্ত (call-এর প্রথম ৫ মিনিট), AI roofer-এর সাথে |
| 21–25 | + Pitch + একটা objection। script **বন্ধ**, শুধু flow card খোলা |
| 26–30 | পুরো call, শুরু → close → next step। প্রতিদিন নতুন persona (`[Dallas]`, নাম, objection বদলাও) |

**🎯 Day 30 milestone:**
- AI roofer-এর সাথে **১০ মিনিটের full mock call, scorecard ≥ ২৮/৪০, পরপর ৩ দিন**
- ৩টা objection script না দেখে সামলানো, তর্ক ছাড়া
- একটা আসল prospect-কে **voice note** পাঠানো (Fazio ladder ধাপ ৩ — live-এর চেয়ে সহজ, retake করা যায়)

**Kill/adjust:** ৩ দিন < ২৮ → যে scorecard item সবচেয়ে কম, শুধু সেই module ৫ দিন repeat।

### Phase 3 — Day 31–60: "Pressure" (৪৫ মিন/দিন)

```
১০ মিন  SRS (module 9, 11, 12 যোগ হবে)
১০ মিন  Objection Gym — app random objection ছোড়ে, ৫ সেকেন্ড timer, তুমি বলো, transcript দেখাও, model answer + move reveal
১৫ মিন  AI role-play — এখন কঠিন persona (rude, interrupts, "just send me the price")
১০ মিন  Loom/voice — সপ্তাহে ২টা আসল Loom রেকর্ড (`03` Loom script), সপ্তাহে ৩টা voice note prospect-কে
```

**🎯 Day 60 milestone:**
- **একটা আসল "can we hop on a call?"-এ কল নেওয়া** (screen share সহ, script খোলা রাখা allowed) — অথবা ৩টা mock call ≥ ৩২/৪০
- Objection Gym: ২০টা random objection-এ ৫ সেকেন্ডের মধ্যে শুরু করা, ১৬+ ঠিক বাক্সে
- Web Speech transcription তোমার কথা ৮৫%+ ঠিক ধরছে (pronunciation proxy)

**Kill/adjust:** transcription < ৮০% পরপর ৫ দিন → দিনে ১০ মিনিট minimal-pair drill (th/d, v/w, ending -s/-ed) যোগ।

### Phase 4 — Day 61–90: "Own the room" (৩০ মিন/দিন + আসল কল)

```
১০ মিন  SRS maintenance (নতুন chunk প্রায় শূন্য — এখন শুধু retention)
১০ মিন  Cold role-play — সপ্তাহে ৩ দিন, নতুন persona, script **বন্ধ**, flow card **বন্ধ**
১০ মিন  Client-side — kickoff call, weekly update by voice, bad-news delivery (module 11)
```

**🎯 Day 90 milestone:**
- একটা live call **script খোলা ছাড়া** — শুধু ৩-বাক্স card
- একটা weekly client update **voice/Loom-এ** (লিখিত না)
- ৩০ দিনে ০টা "sorry for my English" — English line শুধু ঘোষণা হিসেবে, ক্ষমা হিসেবে না

**"Confident" মানে কী, মাপার জন্য:** কথা বলার speed না। **থামতে পারা।** দাম বলার পর ১০ সেকেন্ড চুপ থাকতে পারলে তুমি confident। App-এ এটা মাপা হবে (silence timer)।

---

## ৫. App — কী বানাব (v1, $০ খরচ)

**Budget rule:** মাসে $১৫০-এর মধ্যে কিছুই নতুন যোগ হবে না। তাই: **একটা HTML ফাইল**, phone-first, কোনো server নেই, কোনো subscription নেই।

### Tabs

| Tab | কী করে | কীভাবে ($০) |
|---|---|---|
| **Today** | আজকের SRS queue + আজকের ফেজ-plan + streak | FSRS-lite algorithm, localStorage |
| **Deck** | ১২ module, প্রতিটা chunk-এর card: English · বাংলা · move · mentor · 🔊 play · 🔁 shadow ×৫ · 🎙 record & compare · Again/Hard/Good/Easy | Browser `speechSynthesis` (US voice, free, offline) · `webkitSpeechRecognition` (Chrome Android/desktop, free) |
| **Objection Gym** | random objection → ৫s timer → তুমি বলো → transcript → model answer + বাক্স + move | একই API |
| **Call Simulator** | ১০-মিনিটের call structure timer-সহ (0:00 open → 0:30 questions → 4:00 label → 5:00 pitch → 7:00 objection → 9:00 close), প্রতি ধাপে prompt card; **silence timer** (দাম বলার পর কত সেকেন্ড চুপ ছিলে) | JS timer |
| **Role-play** | `15` §12 prompt-এ persona random করে **এক ট্যাপে copy** → ChatGPT/Claude voice mode-এ paste (দুটোই free tier-এ voice দেয়) | clipboard |
| **Progress** | streak · chunk mastered · scorecard log (৪×১০) · milestone checklist (Day 15/30/60/90) · recording list | localStorage + export/import JSON (phone ↔ laptop) |
| **Never-say** | ৩০টা নিষিদ্ধ pattern + বদলে কী বলবে | static |

### Content pipeline (একবার বানাব, তারপর auto)
`english/build_deck.py` → `03`, `08`, `15`, `17-CP`, `19`, `13` থেকে English লাইন টেনে `deck.json` বানাবে। তুমি script বদলালে deck নিজে বদলাবে। **Source of truth থাকবে তোমার existing ফাইলে**, app-এ copy না।

### v2 (শুধু যদি তুমি চাও, তবুও ~$১–৩/মাস)
- App-এর ভেতরেই AI roofer (Claude API, প্রতি role-play ~১ সেন্ট) — ChatGPT app-এ যাওয়া লাগবে না
- GitHub Pages hosting (লিংক দিয়ে phone-এ খোলা)

### কী বানাব না
- Login/account, cloud sync, native app, ElevenLabs voice ($৫+/mo — browser voice যথেষ্ট), Duolingo-type gamification।

---

## ৬. Timeline — build

| কখন | কী |
|---|---|
| উত্তর পাওয়ার **২৪ ঘণ্টার মধ্যে** | v1 app (Today + Deck + Progress) ১২০ core chunk নিয়ে — Day 1 শুরু করা যাবে |
| **Day 3** | Objection Gym + Never-say |
| **Day 7** | Call Simulator + Role-play tab + বাকি ২৮০ chunk |
| **Day 14** | Module 11 (client meetings) লেখা + ঢোকানো |
| **প্রতি শুক্রবার** | scorecard log দেখে আমি deck-এ weak module reorder করব (`campaign-analyst`-এর মতো, English-এর জন্য) |

**৭ দিনের feedback loop:** `01_CONSTRAINTS.md` অনুযায়ী ৭ দিনের বেশি লম্বা প্ল্যান ভুল প্ল্যান। তাই Day 7-এ প্রথম মাপ: SRS-এ কত chunk "Good", ১০-মিনিট script কত মিনিটে পড়ছো।

---

## ৭. প্রশ্ন ও উত্তর (৩০ সেপ্টেম্বর: ১ Android · ২ ৩০ মিন, যেকোনো সময় · ৩ পরে · ৪ Dihan · ৫ free)

**Build বদলে দেয় এমন প্রশ্ন (এগুলো লাগবেই):**

1. **কোন device-এ practice করবে?** Android phone / iPhone / laptop (Windows)? → speech recognition Chrome-এ (Android + desktop) ভালো চলে, iPhone Safari-তে আংশিক। উত্তর অনুযায়ী record-and-compare ডিজাইন বদলাবে।
2. **দিনে কত মিনিট দিতে পারবে, সত্যি করে?** ২০ / ৩০ / ৪৫? আর **কোন সময়ে** (US সকালের send শেষ হওয়ার পর রাত ২টায়? নাকি বাংলাদেশ দুপুরে)? → ফেজের দৈনিক block এই সংখ্যায় সাজাবো।
3. **Baseline recording:** `19-OBJECTION-CLOSE-PAYMENT.md` Part 5-এর "প্রথম ৩০ সেকেন্ড" অংশটা phone-এ রেকর্ড করে `english/baseline/` ফোল্ডারে রাখো (বা আমাকে বলো কত সেকেন্ড লাগল, কোথায় আটকালে)। → এটা ছাড়া Day 15-এ উন্নতি মাপা যাবে না।
4. **কলে নাম কী বলবে — "Dihan" না "Dee"?** `17-ASTRA` বলে Dee, বাকি সব Dihan। একটা ঠিক করো, app-এর সব লাইনে সেটাই যাবে।
5. **App-এর ভেতরে AI roofer চাও (Claude API key লাগবে, ~$১–৩/মাস), না free ChatGPT/Claude voice app দিয়ে role-play করবে?** → default: free app + এক-ট্যাপ prompt copy।

**Default ধরে নিচ্ছি (আপত্তি থাকলে বলো):**

6. বাংলা ব্যাখ্যা থাকবে শুধু "মানে" আর "move"-এ; বাকি সব English (কারণ চোখও English-এ অভ্যস্ত হতে হবে)। 
7. App ফাইল repo-তেই থাকবে (`english/index.html`), phone-এ local file হিসেবে খুলবে। Public hosting না — কারণ তোমার দাম আর script public page-এ থাকবে। GitHub Pages চাইলে বলো।
8. Recording phone-এই থাকবে, কোথাও upload হবে না।
9. Module 11 (client-side meeting English) Phase 3 থেকে যোগ হবে — এখন client নেই, কিন্তু Wesley/David যেকোনো সপ্তাহে yes বলতে পারে।
10. US accent target। UK (Alan) আলাদা কিছু না — শব্দ একই, শুধু "roof walk" → "roof survey"।

**ঐচ্ছিক (দিলে deck ভালো হবে):**
11. কোনো আসল call/voice note-এর রেকর্ডিং বা reply thread যেখানে তুমি আটকে গিয়েছিলে? → ওই মুহূর্তগুলো Objection Gym-এ প্রথমে যাবে।

---

## ৮. উৎস

**Repo:** `01_CONSTRAINTS.md` · `03-SCRIPTS.md` · `08-NO-CALL-SYSTEM.md` · `13-EXPERT-KNOWLEDGE.md` · `15-SALES-PLAYBOOK.md` · `17-CALL-PRACTICE-7-DAYS.md` · `17-ASTRA-SALES-PROMPT.md` · `19-OBJECTION-SIMPLE.md` · `19-OBJECTION-CLOSE-PAYMENT.md` · ৩০টা YouTube transcript (n-gram analysis)

**Web (গবেষণা):**
- Shadowing systematic review (2025): [tandfonline.com](https://www.tandfonline.com/doi/pdf/10.1080/29984475.2025.2546827) · [ERIC EJ1479870](https://files.eric.ed.gov/fulltext/EJ1479870.pdf) · [STKIP Siliwangi fluency study](https://e-journal.stkipsiliwangi.ac.id/index.php/eltin/article/view/7350)
- Lexical chunks & fluency: [PMC9379275](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9379275/) · [Conti 2025 — chunks & fluency](https://gianfrancoconti.com/2025/03/11/why-teaching-chunks-in-mfl-is-more-effective-for-developing-fluency-a-research-based-perspective/) · [Myles — role of chunks](https://lagb-education.org/wp-content/uploads/2013/08/Myles.pdf)
- 4/3/2 technique (Nation): [TESL-EJ 26.2](https://tesl-ej.org/wordpress/issues/volume26/ej102/ej102a1/) · [Conti — task repetition](https://gianfrancoconti.com/2017/03/04/en-route-to-spoken-fluency-via-task-repetition-the-4-3-2-technique-and-market-place/)
- Spaced repetition / FSRS: [fsrs4anki tutorial](https://github.com/open-spaced-repetition/fsrs4anki/blob/main/docs/tutorial.md) · [FSRS explained (2026)](https://studycardsai.com/blog/anki-fsrs-algorithm)
- CEFR hours: [Cambridge guided learning hours](https://support.cambridgeenglish.org/hc/en-gb/articles/202838506-Guided-learning-hours) · [talkdrill — hours to fluency](https://www.talkdrill.com/blog/how-long-fluent-english/)
- Hormozi speaking style: [X — "more space between words"](https://x.com/AlexHormozi/status/1824824895228051543) · [Speak by Design analysis](https://www.speakbydesign.com/post/best-public-speakers-series-alex-hormozi) · [Shortform — 12 persuasion hacks](https://www.shortform.com/podcast/episode/the-game-w-alex-hormozi-2025-07-21-episode-summary-12-persuasion-hacks-i-use-to-sell-anything-ep-927)
- Voss labels/mirrors/calibrated questions: [Graham Mann notes](https://grahammann.net/book-notes/never-split-the-difference-chris-voss) · [Klenty — Voss for sales](https://www.klenty.com/blog/6-negotiation-tactics-for-salespeople-from-chris-voss/)
- Buying-time phrases for non-natives: [All Ears English 294](https://www.allearsenglish.com/get-confidence-with-these-english-phrases/) · [Talaera — meeting phrases](https://www.talaera.com/meetings/english-phrases-for-meetings/) · [Live-English — non-native meetings](https://live-english.net/business-meetings-english-english-not-mother-tongue/)
- Discovery-call phrases: [Sales Leadership Success — talk time <20%](https://www.salesleadershipsuccess.com/blog/key-phrases-to-use-on-discovery-calls-to-keep-talk-time-under-20) · [Talaera — sales vocabulary](https://www.talaera.com/industry-specific-english/sales-vocabulary/)
- Free voice tools: [Claude voice mode — all plans](https://promptoptimizer.tools/blog/how-to-use-claude-voice-mode) · [ChatGPT vs Claude voice 2026](https://choosely.ai/ai-radar/chatgpt-voice-vs-claude-voice-2026)
- Web Speech API support: [MDN SpeechRecognition](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition) · [caniuse](https://caniuse.com/speech-recognition) · [addpipe deep dive — Chrome 139 on-device](https://blog.addpipe.com/a-deep-dive-into-the-web-speech-api/)

---

*সংঘাত হলে `07-FAZIO-SYSTEM.md` জেতে · দাম locked ($350/mo + $300/show, no setup) · English practice দিনের send quota-র পরে, আগে না।*
