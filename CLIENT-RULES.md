# MOD Media: client rules for the website

Instructions from Jamie Kempf (MOD Media). Every page, template, email and spreadsheet must follow them.

## 1. No routes
- **Jamie's words:** "Please remember to remove all the 'routes' that are currently listed on our site. We are strictly running large daily/weekly/monthly campaigns."
- **What it means:** MOD Media no longer sells route packages, such as Daily Route Advertising, Dallas Day Routes, Dallas Night Routes, Frisco Routes and City Routes.
- **On the new site:**
  - The word "route" doesn't appear anywhere: not in the text, page titles, Google descriptions or links. Where a road is meant, write "road", "corridor" or "street".
  - Every old route page redirects to a campaign or city page. The map is in the Redirects tab of the plan spreadsheet.
- **What MOD Media sells:** only daily, weekly and monthly campaigns, plus multi-city and agency campaigns.
- **City pages are not routes.** They describe where those campaigns can run (areas, venues, events) and lead to the same quote form. They exist so local Google searches like "mobile billboard Dallas" find MOD Media.
- **Last checked:** Nov 30, 2026. The word "route" was on none of the 19 pages.

## 2. No prices
- **Jamie's answer:** no prices on the website, because they vary too much.
- **What that rules out:**
  - "from $X" prices
  - price ranges, including market averages
  - budget dropdowns with dollar amounts
- **What pages may say:**
  - Every campaign is quoted to fit.
  - More days and more trucks lower the price per day.
  - Travel fees can apply outside Dallas–Fort Worth, depending on distance.

## 3. No MOD Media web address or phone number in videos and photos
- **Jamie's instruction (Dec 2, 2026):** don't show MOD Media's web address or phone number on the videos.
- **What's removed:**
  - "ModMediaDFW.com", "ModMediaAds.com" and 469.279.2511 printed on the trucks
  - website and phone watermarks on photos
- **What stays:** phone numbers and websites inside clients' own ads, such as ALPA's.
- **How it was done:**
  - The drone shots where the trucks show the contact details were cut from the highlight reel.
  - The watermark text was erased from the Dallas sunset photo, keeping the MOD logo.
- **Also excluded:** clips where a client's ad shows a price ("$1,500", "$149", "Get $100", "Play $5 Get $50") are left out or trimmed, following the no-prices rule.

## 4. Facts Jamie confirmed
- **Screens:** 1920 × 1080 on each side, 1200 × 1080 on the rear.
- **Hours:** one campaign day is 8 hours of activation.
- **Reports:** Mobilytics impressions reports are not automatic. They're available when the client asks.
- **Results:** don't publish the Dec 2024 – Jan 2025 figures (542,375 impressions). Results vary a lot.
- **Fort Worth and Arlington:** both served, each about 15–20 minutes from Dallas.
- **Outside DFW:** no minimum campaign length.
- **Quote requests:** go to info@modmediaads.com.
- **Reply time:** Jamie replies to quote requests within the day.
- **Sound:** the trucks can play sound with the ads.
- **Social media:** Facebook (facebook.com/profile.php?id=100088542497714) and Instagram (@modmediaadsllc).
- **Rentals (Dec 13):** a driver is always included. Jamie is OK with the words "rent" and "rental" on the site, for SEO.
- **Political campaigns (Dec 19):** Jamie: "Yes we do political campaigns all the time. In fact, that's the busiest time of year for us. No rules other than no foul language or gestures." Texas ads still need the "political advertising" paid-for disclosure.
- **Approved (Dec 3):** the page list, the Dec 14 launch date, and the permit and stadium answers on the Dallas, Fort Worth and Arlington pages.

## 5. Brands and competitor
- **Brands to feature:** HP, Choctaw Casinos, Jackson Hewitt Tax Service, Academy Sports + Outdoors, NFL, KHAITE, Intuit, Fiesta Food Marts, Cricket Wireless, Big 12 Conference, JD Sports, Wild Planet.
- **Competitor:** LuxMedia (theluxtruck.com) is the biggest competitor in DFW. Jamie is fine with copying its keywords and approach.

## 6. Quote email setup (Dec 6, 2026)
- **What happens to a quote request:**
  - Every quote form sends it to **info@modmediaads.com**, with a BCC to Jayce.
  - It comes from **website@modmediadfw.com**, and its Reply-To is the visitor's email.
  - It's also saved in WordPress (Elementor → Submissions).
- **How it's sent:** the **FluentSMTP** plugin sends through **Brevo** (smtp-relay.brevo.com:587). The Brevo account is Jayce's (toijayce@gmail.com).
- **Domain authentication:** modmediadfw.com is verified in Brevo (`brevo-code` TXT, `brevo1`/`brevo2` DKIM CNAMEs). Keep the single `_dmarc` record (`p=reject`): never add a second one.
- **Tested Dec 6:** delivered in 3 seconds, with SPF, DKIM and DMARC all PASS.
- **Spam protection (Dec 14):** every quote form (19 pages and the 2 page templates) has a hidden honeypot field (`mm_hp`). Bots that fill it in are rejected, nothing is saved and no email is sent. If spam still gets through, the next step is reCAPTCHA v3 in Elementor → Settings → Integrations, which needs free keys from Google.
- **If emails stop:**
  - check WordPress → Settings → FluentSMTP → Email Logs, and the Brevo SMTP key
  - leads are never lost: they're always saved in Elementor → Submissions
