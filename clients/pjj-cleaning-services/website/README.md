# PJJ হোমপেজ — Elementor (ফ্রি) টেমপ্লেট

আগের ডিজাইনটাই (`pjj-home-elementor.html`) Elementor-এর **নিজস্ব widget** দিয়ে আবার বানানো হয়েছে। প্রতিটা লেখা, ছবি, বাটন, কার্ড আলাদা widget — ক্লিক করে এডিট, drag & drop করে সরানো, ডুপ্লিকেট/ডিলিট সব করা যাবে। কোনো Pro ফিচার লাগবে না।

## ফাইল

| ফাইল | কাজ |
|---|---|
| `pjj-home-elementor-template.json` | এটাই Elementor-এ import করবেন |
| `images/hero-kitchen.png` | Hero সেকশনের ছবি |
| `images/why-us-team.png` | "Why choose us" সেকশনের ছবি |
| `images/quote-living-room.png` | Free quote সেকশনের পাশের কার্ডের ছবি |
| `build_elementor.py` | টেমপ্লেট আবার বানানোর স্ক্রিপ্ট (আপনার লাগবে না) |

## Import করার ধাপ (১০ মিনিট)

1. **Elementor আপডেট আছে কিনা দেখুন** — 3.24 বা নতুন। `Elementor → Settings → Features`-এ **Flexbox Container = Active** থাকতে হবে (নতুন সাইটে এটা আগে থেকেই on)।
2. `WordPress Dashboard → Templates → Saved Templates → Import Templates` → `pjj-home-elementor-template.json` বেছে **Import Now**।
3. `Pages → Home → Edit with Elementor`। পুরনো content থাকলে Navigator থেকে মুছে দিন।
4. নিচের ফোল্ডার আইকন (**Add Template**) → **My Templates** → "PJJ Home — Elementor (free)" → **Insert**।
5. **ফুল উইডথ:** বাম-নিচের ⚙️ (Page Settings) → **Page Layout → Elementor Canvas**। এতে থিমের হেডার/ফুটার/সাইডবার সরে যায়, পেজ পুরো স্ক্রিন জুড়ে থাকে, আর টেমপ্লেটের নিজের হেডার-ফুটার দেখায়।
   - থিমের হেডার/ফুটার রাখতে চাইলে **Elementor Full Width** বেছে নিন, তারপর Navigator থেকে "Top bar", "Header" আর "Footer" সেকশন ডিলিট করুন।
6. **Update** চাপুন।

## ছবি বসানো

Import করার সময় পুরনো সাইটের ছবি (logo, ISO, SMAS badge, পুরনো hero ছবি) নিজে থেকে Media Library-তে চলে আসে। আপনার ৩টা নতুন ছবি বসাতে:

1. `images/` ফোল্ডারের ৩টা ছবি `Media → Add New` দিয়ে upload করুন।
2. Elementor-এ ছবিতে ক্লিক → বাম প্যানেলে **Choose Image** → নতুন ছবি বেছে নিন।
   - Hero (উপরের বড় ছবি) → `hero-kitchen.png`
   - Why choose us → `why-us-team.png`
   - Free quote-এর পাশের কার্ড → `quote-living-room.png`

> ছবিগুলো ছোট সাইজের (৪০০–৬০০px)। বড় স্ক্রিনে ঝকঝকে দেখাতে ১৬০০px বা বড় ছবি দিলে ভালো হয়।

## সেকশনগুলো (Navigator-এ এই নামেই দেখাবে)

Navigator খুলতে `Ctrl + I` (Mac-এ `Cmd + I`)। সেকশন টেনে উপর-নিচ করা যায়, right-click করে Duplicate/Delete করা যায়।

1. **Top bar** — ফোন, ইমেইল, সোশ্যাল (মোবাইলে লুকানো থাকে)
2. **Header** — লোগো, মেনু (৭টা পেজ লিংক), Book appointment বাটন
3. **Hero** — headline, ২টা বাটন, trust লাইন, ছবি + 5.0 রেটিং কার্ড
4. **Feature cards** — ৩টা কার্ড
5. **Services** — ৯টা সার্ভিস কার্ড, প্রতিটার "Learn more" নিজের পেজে যায়
6. **Why choose us** — ছবি + ৬টা পয়েন্ট
7. **Accreditations** — ISO, SMAS, DBS কার্ড
8. **Offer band** — 30% off, বাটন → Contact পেজ
9. **Google reviews** — ৫টা রিভিউ কার্ড + "Read all reviews"
10. **Service areas** — ১৬টা এলাকা + Google Map
11. **FAQs** — ৭টা প্রশ্ন (Toggle widget)
12. **Free quote** — ফর্মের বদলে বাটন, ক্লিক করলে **/contact-us/** পেজে যায়
13. **Footer** — সব লিংক, যোগাযোগ, কপিরাইট

## লিংক

সব লিংক বসানো আছে: `/` · `/about-us/` · `/services/` · `/contact-us/` · `/blogs/` · `/join-us/` · `/customer-reviews/` · আর ৭টা সার্ভিস পেজ। "House cleaning" আর "Deep cleaning"-এর আলাদা পেজ নেই, তাই ওগুলো `/services/`-এ যায়।

## কয়েকটা টিপস

- **মোবাইল/ট্যাবলেট দেখতে:** Elementor-এর নিচে 🖥️ আইকন → Tablet / Mobile। সব কলাম ট্যাবলেট আর ফোনে নিজে থেকে নিচে নামে।
- **কনটেন্ট-ও কিনারা পর্যন্ত ছড়াতে চাইলে:** সেকশন সিলেক্ট → Layout → **Content Width → Full Width**। এখন ব্যাকগ্রাউন্ড কিনারা পর্যন্ত যায়, লেখা মাঝখানে 1240px-এর মধ্যে থাকে।
- **মোবাইল মেনু:** ফ্রি Elementor-এ hamburger মেনু (Nav Menu widget) নেই, ওটা Pro-তে আছে। তাই মোবাইলে মেনুর লিংকগুলো মাঝখানে ২ লাইনে সাজানো থাকে।
- **এলাকার chip-গুলো** একটা Text Editor-এ আছে। নতুন এলাকা যোগ করতে **Text** ট্যাবে গিয়ে একটা `<span ...>` লাইন কপি করে নাম বদলান।
- **Google Map** একটা HTML widget-এ আছে। বদলাতে চাইলে Google Maps থেকে নতুন embed কোড পেস্ট করুন।

## Test করা হয়েছে

টেমপ্লেটটা একটা আসল WordPress + Elementor-এ import করে test করা হয়েছে: কোনো error ছাড়াই import হয়েছে, ১৩টা সেকশনই ঠিকঠাক render হয়েছে, আর Desktop (1440px), iPad (820px) আর Phone (390px)-এ কোথাও পাশে scroll আসে না। Screenshot আছে `preview/` ফোল্ডারে। ওখানে logo আর ISO/SMAS badge খালি দেখাচ্ছে কারণ test পরিবেশ থেকে পুরনো সাইটের ছবি নামানো যায়নি। আপনার সাইটে import করলে ওগুলো নিজে থেকেই চলে আসা উচিত, না এলে Media থেকে বসিয়ে দেবেন।
