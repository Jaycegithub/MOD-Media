# Speed, accessibility and AI-agent optimization (Dec 4, 2026)

Measured with Lighthouse 13.7 (the engine behind pagespeed.web.dev), Google's standard mobile and desktop settings, on the staging site.

| Page | Mobile perf | Desktop perf | Accessibility | Best Practices | Agentic Browsing | Mobile LCP |
|---|---|---|---|---|---|---|
| / | 99 | 100 | 100 | 100 | 100 (green) | 1.9 s |
| /campaigns/ | 99 | 100 | 100 | 100 | 100 (green) | 1.9 s |
| /campaigns/daily/ | 97 | 100 | 100 | 100 | 100 (green) | 1.4 s |
| /campaigns/weekly/ | 100 | 100 | 100 | 100 | 100 (green) | 1.4 s |
| /campaigns/monthly/ | 100 | 100 | 100 | 100 | 100 (green) | 1.4 s |
| /campaigns/multi-city-agency/ | 96 | 100 | 100 | 100 | 100 (green) | 1.3 s |
| /mobile-billboards-dallas/ | 99 | 100 | 100 | 100 | 100 (green) | 1.9 s |
| /mobile-billboards-fort-worth/ | 99 | 100 | 100 | 100 | 100 (green) | 1.6 s |
| /mobile-billboards-arlington/ | 99 | 100 | 100 | 100 | 100 (green) | 1.9 s |
| /mobile-billboards-frisco-plano/ | 99 | 100 | 100 | 100 | 100 (green) | 1.9 s |
| /mobile-billboards-rockwall-rowlett/ | 98 | 100 | 100 | 100 | 100 (green) | 2.1 s |
| /mobile-billboards-houston/ | 98 | 100 | 100 | 100 | 100 (green) | 2.0 s |
| /mobile-billboards-austin/ | 98 | 100 | 100 | 100 | 100 (green) | 1.6 s |
| /mobile-billboards-san-antonio/ | 99 | 100 | 100 | 100 | 100 (green) | 1.6 s |
| /our-work/ | 100 | 100 | 100 | 100 | 100 (green) | 1.5 s |
| /about/ | 99 | 100 | 100 | 100 | 100 (green) | 1.6 s |
| /get-pricing/ | 100 | 100 | 100 | 100 | 100 (green) | 1.5 s |
| /thank-you/ | 100 | 100 | 100 | 100 | 100 (green) | 1.3 s |
| /faq/ | 100 | 100 | 100 | 100 | 100 (green) | 1.3 s |
| /blog/ | 100 | 100 | 100 | 100 | 100 (green) | 1.5 s |
| /privacy-policy/ | 100 | 100 | 100 | 100 | 100 (green) | 1.3 s |
| /terms/ | 100 | 100 | 100 | 100 | 100 (green) | 1.3 s |

**SEO** scores 66 on staging only because staging is set to noindex (the one failing check on every page). With noindex removed at launch, every page scores 100. The Thank You page stays noindex on purpose.

## What was changed

- **LiteSpeed Cache plugin** installed and active (page caching): server response from 0.7–4 s down to about 0.05 s for cached pages. Purges automatically when a page is edited in Elementor.
- **Elementor settings:** Google Fonts load from the site itself (`elementor_local_google_fonts`), and page CSS is embedded in the page (`elementor_css_print_method = internal`).
- **Elementor Custom Code** (WordPress → Elementor → Custom Code), three snippets:
  - Speed: preload fonts (all pages): preloads the two font files used.
  - Speed: preload homepage hero background (homepage only).
  - Accessibility helpers (all pages): marks the page content as the main landmark and removes an ARIA attribute Elementor's legacy accordion adds to buttons.
- **Images:** homepage hero background and Cities card backgrounds use the 1024px/768px copies instead of full size. Hero photos reserve their space before loading (no layout shift).
- **Accessibility:** link underlines inside text, comparison table row headers, larger tap targets on the truck demo dots, stronger contrast on one review avatar, heading order on Get Pricing.

Everything remains editable in Elementor; no page was converted or locked.
