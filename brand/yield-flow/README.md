# Yield Flow — Brand Logo Kit

**বানানো:** ২ অক্টোবর ২০২৬ · সব ফাইল vector (SVG) + transparent PNG · ফন্ট embedded (path-এ convert করা), তাই যেকোনো জায়গায় একইরকম দেখাবে।

Preview: `png/_preview-sheet.png`

## ধারণা (concept)

Mark-টা একটা **Y**, দুইটা অংশ দিয়ে বানানো:

- **সোজা bar (navy)** = outreach / input — straight, deliberate, কোনো অতিরিক্ত কিছু নেই
- **Flowing ribbon (green)** = flow → উপরে সরু, নিচে মোটা হয়ে stem হয়েছে = **yield**। মানে: যা ঢোকে, তা বেরিয়ে আসে বড় হয়ে।

দুইটা মিলে একটা Y হয়, কিন্তু কোনো generic "Y" font-letter না — এটা custom geometry, কোনো stock icon library-তে নেই।

## ⚠️ বানান — Yield না Yeild

তুমি লিখেছিলে **"Yeild Flow"**। ইংরেজিতে সঠিক বানান **Yield** (i আগে, e পরে)। US prospect-এর কাছে "Yeild" টাইপো মনে হবে — credibility-র জন্য ক্ষতিকর। তাই primary সব ফাইল **Yield Flow** বানানে।

তবু যদি ইচ্ছা করে "Yeild" রাখতে চাও (unique domain-এর জন্য), সেটার ফাইলও আছে: `*-alt-spelling.svg` / `png/alt-spelling-*.png`।

Domain note (২ অক্টোবর DNS check): yieldflow.com / .io / .co / getyieldflow.com — সবগুলোতে DNS record আছে (সম্ভবত taken)। `yieldflow.agency`-তে কোনো record নেই — কিনতে পারলে ভালো। Registrar-এ গিয়ে নিশ্চিত হও।

## রং (colors)

| নাম | HEX | ব্যবহার |
|---|---|---|
| **Ink Navy** | `#0B1E3F` | wordmark, bar, dark background |
| **Yield Green** | `#19C37D` | ribbon/stem accent, CTA button |
| White | `#FFFFFF` | dark background-এ logo |
| Paper | `#F6F8FB` | হালকা background (optional) |

## টাইপোগ্রাফি

- Wordmark: **Manrope ExtraBold (800)**, tracking −3% — SVG-তে path হিসেবে embedded, ফন্ট install লাগবে না
- Website/doc-এ body text: Manrope 400/600 (Google Fonts, free) — অথবা Inter

## ফাইল

| ফাইল | কোথায় ব্যবহার |
|---|---|
| `yield-flow-logo-horizontal.svg` | **প্রধান logo** — website header, proposal, Loom thumbnail |
| `yield-flow-logo-horizontal-white.svg` | navy/dark background-এ |
| `yield-flow-logo-horizontal-ink.svg` | এক রঙে print, fax, stamp |
| `yield-flow-logo-horizontal-white-mono.svg` | ছবির উপরে, সাদা এক রঙ |
| `yield-flow-logo-stacked.svg` | square জায়গায় (social post, slide cover) |
| `yield-flow-mark-color.svg` | শুধু mark — avatar, watermark |
| `yield-flow-icon-ink.svg` / `-green.svg` / `-white.svg` | LinkedIn / Instantly / Gmail profile picture (rounded tile) |
| `yield-flow-favicon.svg` + `png/favicon-32/64/512.png` | website tab icon |
| `png/logo-horizontal-600-email-signature.png` | **cold email signature** — 600px, হালকা ফাইল |
| `png/logo-horizontal-2400.png` ইত্যাদি | যেখানে SVG চলে না (Canva, Google Docs, Loom) |

## ব্যবহারের নিয়ম

1. **Clear space:** logo-র চারপাশে mark-এর উচ্চতার অর্ধেক ফাঁকা রাখো।
2. **Minimum size:** horizontal logo ২৪px উচ্চতার নিচে না; শুধু mark ১৬px পর্যন্ত চলে।
3. **রং বদলাবে না**, stretch করবে না, gradient/shadow/outline যোগ করবে না।
4. Dark background → white version; ছবির উপরে → white-mono।
5. Cold email-এ: email 1-2 তে কোনো image না (deliverability rule) — signature-এ শুধু text। Logo ব্যবহার হবে proposal, Loom, LinkedIn, website-এ।

## আবার generate করা

`src/build.py` সব SVG বানায় (geometry + wordmark)। চালাতে: `pip install fonttools uharfbuzz`, Manrope-ExtraBold.ttf `fonts/`-এ রাখো, তারপর `python3 src/build.py <src-dir> <out-dir>`। রং/বানান বদলাতে শুধু script-এর উপরের constant বদলাও।
