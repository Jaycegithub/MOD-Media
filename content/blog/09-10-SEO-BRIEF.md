# Two new articles: SEO brief and QA (Dec 26, 2026)

Status: **published Dec 26, 2026** (posts 218 and 219, media 230–233, redesigned Dec 26). Article sources: `09-lawyer-billboards.html`, `10-dallas-trade-shows.html`. Graphics: `images/`.

## Research summary

- **Site audit:** 8 published posts (cost, mobile vs static, event planning, DOOH, guerrilla, billboard design, political, SXSW). Neither topic below overlaps them.
- **Search Console (Dec 14–21):** the site already gets impressions for trade-show questions, e.g. "where can i get high impact awareness advertising near trade shows" (#10.5).
- **Keywords Everywhere:** existing data for 1,079 keywords was reused first. One extra batch (2 seeds × related + people-also-search, 55 new keywords) used **155 credits** (82,085 → 81,930).
- **Competitors:**
  - "lawyer billboard" is ranked by news features (The Hustle, Mental Floss, LAist) and billboard-company listicles (Blip, OUTFRONT, Alluvit). None cover the Texas bar rules or mobile LED trucks; most are national and generic.
  - "dallas trade shows" is ranked by aggregators (showsbee, tradefest, neventum, globy) with conflicting dates, plus the Dallas Market Center calendar. None give exhibitor advice.

## Article 1: Lawyer billboards

| Item | Detail |
|---|---|
| Title / H1 | Lawyer Billboards: What Works, Texas Rules and Examples for Law Firms |
| Primary keyword | lawyer billboard: 880/mo, $12.75 CPC, competition 0.06 (Keywords Everywhere, US) |
| Secondary | attorney billboard (110/mo, $3.98); law firm billboard (140, $7.60); personal injury billboard (90, $17.15); personal injury lawyer billboard (90); best lawyer billboards (90) |
| Search intent | Commercial research: law firms deciding on and planning billboard ads |
| Meta title (53) | Lawyer Billboards: What Works, Texas Rules & Examples |
| Meta description (154) | How to plan a lawyer billboard that brings calls: design tips, sample headlines by practice area, mobile vs static, and the Texas State Bar rules for ads. |
| Slug | /lawyer-billboards/ |
| Length | about 2,080 words, 7 H2s, 14 H3s, 7 FAQs |
| Featured image | Media 137: Jackson Hewitt Tax Service ad on a MOD Media truck at night (a professional-services client, MOD's own photo) |
| In-article images | `mod-media-lawyer-billboard-checklist-texas.webp` (1200×800). Alt: "Texas lawyer billboard checklist: what the ad should show and what State Bar rules require" |
| | `mod-media-law-firm-billboard-led-truck-mockup.webp` (1200×675, fictional firm). Alt: "Sample attorney billboard layout on an LED truck side screen and rear screen, for a fictional law firm" |
| Internal links (all 200) | /billboard-design/, /mobile-billboard-vs-static-billboard-dallas/, /mobile-billboard-truck-cost/, /campaigns/monthly/, city pages (Dallas, Arlington, Fort Worth, Houston, San Antonio), /get-pricing/ |
| External (all 200) | Lamar design tips; Texas Disciplinary Rules 7.02 and 7.04 (legalethicstexas.com); State Bar of Texas Advertising Review page |

## Article 2: Dallas trade shows 2027

| Item | Detail |
|---|---|
| Title / H1 | Dallas Trade Shows 2027: Venues, Key Dates and How Exhibitors Stand Out |
| Primary keyword | dallas trade shows: 260/mo, $1.17 CPC, competition 0.04, steady all year |
| Secondary | dallas convention center events (170/mo); trade show marketing (260, $2.43); b2b trade show (170); trade show booth ideas (590) |
| Search intent | Informational and planning: exhibitors and marketers looking for Dallas shows and how to make the most of them |
| Meta title (49) | Dallas Trade Shows 2027: Venues, Key Dates & Tips |
| Meta description (150) | Dallas trade shows in 2027: key dates at Dallas Market Center and the convention center, booth ideas, and how exhibitors get noticed outside the hall. |
| Slug | /dallas-trade-shows/ (no year, so the page can be updated each year) |
| Length | about 1,780 words, 7 H2s, 10 H3s, 7 FAQs, a 16-row date table |
| Featured image | Media 143: Dallas skyline at sunset (MOD's own photo, 1200×902) |
| In-article images | `mod-media-dallas-trade-show-calendar-2027.webp` (1200×800). Alt: "2027 Dallas trade show calendar by month, with January and June as the busiest market months" |
| | `mod-media-trade-show-marketing-plan-led-billboard.webp` (1200×675). Alt: "Trade show marketing plan: before the show, during the show with a mobile LED billboard, and after the show" |
| Internal links (all 200) | /billboard-design/, /campaigns/daily/, /campaigns/weekly/, /campaigns/multi-city-agency/, /plan-led-truck-campaign-event-grand-opening/, /mobile-billboards-fort-worth/, /get-pricing/ |
| External | Dallas Market Center calendar, dallasconventioncenter.com and its expansion page, wesatradeshow.com, swvs.org (all 200); buildexpousa.com (blocks automated checks with 403, but the page was read and the date confirmed) |

**Linking the two new articles:** they serve different audiences (law firms, exhibitors), so a link between them would be forced. I left it out.

## Structured data

Both articles get the existing site pipeline when published:
- BlogPosting, BreadcrumbList and WebPage, plus MOD Media as LocalBusiness (`wordpress-build/schema.py`)
- FAQPage, built from the FAQ section

Rerun `schema.py build` and then `publish` after publishing.

## QA report

**Checked and fixed:**
- Every fact traced to a source:
  - Texas Rules 7.02(a), (b) and (c) and 7.04(a) and (c), plus the comment to 7.03, read on legalethicstexas.com
  - fee amounts read on texasbar.com
  - all 2027 dates read on the organizers' or venues' own sites on Dec 26, 2026
- Removed one claim I couldn't support ("one of the busiest trade show cities in the US").
- Site rules:
  - no "$" (State Bar fees written as "100 dollars" and "250-dollar")
  - no MOD prices, no word "route"
  - MOD facts only from CLIENT-RULES.md: screens, Mobilytics on request, daily/weekly/monthly, reply within the day
- Keywords: the primary keyword is in the title, H1, first paragraph, a heading and the slug. Secondary keywords appear naturally. "trade show marketing" was missing, so it was added twice.
- Alt text shortened to about 120–140 characters.
- Graphics checked by eye: no cut-off or overlapping text.
- Graphic sizes: 40–55 KB each as WebP.
- All internal links resolve (200).

**Limitations, and what still needs a person:**
1. **Jamie must confirm MOD Media accepts law firm ads.** It isn't in CLIENT-RULES.md; this is the political-post lesson. Also ask whether she has run any for a law firm (a real example would strengthen the article).
2. **Legal content is a summary, not legal advice** (stated in the article). Rule 7.01 (past results) was not read in full, so the article only points to it.
3. **The trade-show dates can change.** The article says to confirm with organizers. Re-check in mid-2027 and update the page for 2028.
4. **Organizer rules on outside advertising:** the article tells readers to check the exhibitor manual. I didn't verify any specific show's policy.
5. **Rankings can't be promised.** Lawyer billboard has low keyword competition but strong national pages. Dallas trade shows is mostly aggregators, which is a realistic page-1 target.
6. Not yet checked inside the WordPress post template (mobile table overflow, image sizes). That happens at publishing, as with the earlier posts.
