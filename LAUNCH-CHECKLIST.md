# MOD Media launch checklist: Monday, Dec 14, 2026

The live copy, with tick boxes, is the "Launch checklist" tab in the plan spreadsheet. Both sites are on Hostinger:
- the old site (Astra theme) is on modmediadfw.com, at 212.85.28.111
- the new site is the staging site, at healthy-mediumaquamarine-elk-60.hostingersite.com

DNS is at GoDaddy.

## Before launch
1. **Dec 10–13:** Jamie reviews the staging site. Fixes go in the same day.
2. **Dec 10–13:** Jamie reads the Privacy Policy and Terms.
3. **Dec 10–13:** Jamie gets Owner access in Search Console and Administrator access in Analytics.
4. **Dec 12:** final link, form, menu and phone check on staging.
5. **Dec 13:** lower the TTL of the `@` and `www` A records in GoDaddy to 600 seconds.
6. **Dec 13:** tell Jamie the launch time (Monday morning).

## Launch day
7. Back up the old site in Hostinger, and download both the files and the database. Keep them for 30 days or more.
8. Back up the staging site.
9. Move the old site to a temporary domain. It stays available as a fallback.
10. Connect modmediadfw.com (no www) to the new site in Hostinger.
11. If the IP changed, update the `@` and `www` A records in GoDaddy. Don't touch:
    - the MX record
    - TXT records: SPF, google-site-verification, brevo-code
    - `_dmarc`
    - the brevo1 and brevo2 DKIM records
12. Install SSL and turn on Force HTTPS.
13. Run Elementor → Tools → Replace URL, from the staging address to `https://modmediadfw.com`. Also update the 3 Custom Code snippets (font preload, hero preload, accessibility).
14. Untick "Discourage search engines". The Thank You page stays noindex.
15. Add the 22 redirects from the Redirects tab (including the old analytics PDF) as 301s, and test each one. Done Dec 14 with the free Redirection plugin (Tools → Redirection, group "Old site (launch Dec 14)"), because Rank Math cannot add them through its API. Query strings such as ?fbclid are passed through.
16. Check that www and http both redirect (301) to `https://modmediadfw.com/`.
17. Purge LiteSpeed Cache, and run Elementor → Regenerate CSS & Data.
18. Submit `https://modmediadfw.com/sitemap_index.xml` in Search Console, and request indexing for the key pages.

## Live tests
19. Send a test quote form: it should reach the Thank You page, with an email to info@ and the BCC to Jayce.
20. Tap to call and tap to text on a phone.
21. Check GA4 Realtime for page_view, generate_lead, call_click and text_click.
22. Run the full link and page check on the live domain. No staging links should remain.
23. Run PageSpeed on the live domain: the target is 95+, with SEO at 100.
24. Tell Jamie the site is live.

## After launch
25. **Dec 15–21:** daily checks of Search Console, form emails, leads and links. In Search Console → Pages, check that www.modmediadfw.com/ drops out and only https://modmediadfw.com/ stays indexed.
26. **After the first leads:** star generate_lead, call_click and text_click as key events in GA4.
27. **Dec 15–21:** rotate the WordPress application password used for the build.
28. **After 30 days:** delete the old site, keeping the downloaded backup.

## Rollback
29. If needed: connect modmediadfw.com back to the old site in Hostinger, and restore the old IP in GoDaddy if it changed. The old site is untouched.

## Launch-day notes (Dec 14)
- **Google visibility:** "Discourage search engines" unticked and LiteSpeed purged. All 21 public pages are `index, follow`; Thank You stays `noindex, follow`.
- **Fonts:** Elementor's local Google Fonts CSS files (`uploads/elementor/google-fonts/css/`) still pointed to the staging address, so the heading font failed to load. Clearing the Elementor cache did not regenerate them. Fixed by adding the same `@font-face` rules with live paths to Custom Code snippet 154 ("Speed: preload fonts"), inside `<style id="mm-font-fix">`. The rules are saved in `wordpress-build/font-fix.css`. Verified: headings render in Plus Jakarta Sans and body text in Inter, with no console errors.
- **Lab scores on the live domain:**
  - Accessibility, Best Practices, SEO and Agentic Browsing: 100 on all pages tested.
  - Performance on desktop: 94–97.
  - Performance on mobile: 82–91, lower than on staging. Two likely causes:
    1. The live domain is served straight from the origin, while staging went through Hostinger's CDN (`free.cdn.hstgr.net`).
    2. Images on the homepage have no `loading="lazy"`, so all 34 load at once.
  - Confirm with pagespeed.web.dev before changing anything.
- **Social sharing (Dec 14):**
  - Share image: `wordpress-build/og/mod-media-og-dallas-led-billboard-truck.jpg`, 1200×630, media ID 165. It's cropped from the clean Dallas skyline photo (no MOD web address or phone).
  - It's set as the Rank Math Facebook/Open Graph image on all 22 pages, and X (Twitter) uses the same image. Blog posts use their featured image.
  - The homepage has its own social title and description.
