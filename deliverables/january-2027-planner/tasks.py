# MOD Media January 2027 task data. Dates and times are Taipei (UTC+8).
PM, DEV, SEO, RPT = 'S1 Parent – Project Management', 'S2 Website Development', 'S3 SEO', 'S4 Reporting & Analytics'
WD, WS, WM = 'Website Development', 'SEO', 'Management & Reporting'

T = []
def t(**k): T.append(k)

# ---------- WEEK 1 (Jan 4–10; Jan 1–3 holiday) ----------
t(id='PM-01', d=4, t='09:00', h=1, ws=WM, cat='Project setup', ses=PM, pri='Critical', page='All / accounts',
  name='January kickoff: confirm tool access and working rules',
  desc='Confirm which tools every session can really use before any work starts: WordPress REST access, Search Console, GA4, Keywords Everywhere, Google Sheets/Drive, PageSpeed Insights. Record gaps.',
  deliv='Access checklist (tool → working / not working / needs Jayce) in the Notes of this task and in the Guide tab.',
  deps='None', appr=False, test='Each tool checked with a real read-only call, not assumed.', crit='Every tool marked with a verified status.',
  role='Senior Website Development & SEO Project Manager',
  steps=['Test read-only access to the WordPress REST API (list pages and posts).', 'Check whether Search Console data is available (connector, export or Jayce screenshot).', 'Check GA4 access for key events (generate_lead, call_click, text_click, email_click, quote_click).', 'Check Keywords Everywhere credits remaining.', 'List every tool that is missing and what Jayce must do to enable it.', 'Update the Guide tab access table.'])
t(id='RP-01', d=4, t='10:30', h=1.5, ws=WM, cat='Baseline', ses=RPT, pri='Critical', page='Whole site',
  name='Record January baselines (Search Console, GA4, index status)',
  desc='Pull the real starting numbers for January KPIs: last-28-day clicks, impressions, CTR and average position; indexed and not-indexed pages; GA4 lead events since launch (Dec 14).',
  deliv='KPI Tracker "Baseline" column filled with sourced numbers; anything unavailable marked "To Be Confirmed".',
  deps='PM-01', appr=False, test='Every number has a source and date range in Notes.', crit='All baseline cells filled or marked To Be Confirmed.',
  role='SEO Reporting & Analytics Manager',
  steps=['Search Console → Performance → Search results, last 28 days: record clicks, impressions, CTR, average position.', 'Search Console → Pages: record indexed and not-indexed counts and the main not-indexed reasons.', 'GA4: count generate_lead, call_click, text_click, email_click and quote_click since Dec 14 (quote_click only since Dec 28).', 'Write each value into the KPI Tracker Baseline column with source and date range in Notes.', 'Do not estimate; mark missing values "To Be Confirmed".'])
t(id='PM-02', d=4, t='22:00', h=1, ws=WM, cat='Client coordination', ses=PM, pri='Critical', page='—',
  name='Email Jamie: the 5 January inputs (draft for Jayce first)',
  desc='One email asking Jamie for: Google Business Profile access, OK for law firm ads, facts for 2 case studies, where reviews live (review link), OK to quote published industry price ranges. Sent during Texas business hours.',
  deliv='Email draft approved by Jayce, then sent; replies logged in Notes.',
  deps='None', appr=True, test='Draft checked against CLIENT-RULES.md; no claims Jamie has not confirmed.', crit='Email sent after Jayce approves; answers recorded.',
  role='Senior Website Development & SEO Project Manager',
  steps=['Draft a short, friendly email to Jamie (MOD Media owner) with the 5 numbered questions and why each matters in one line.', 'Show the draft to Jayce and wait for approval.', 'After approval, send it (Texas business hours).', 'Log each answer in the Notes of the dependent tasks (SEO-11, SEO-12, DEV-10, SEO-19).'])
t(id='DEV-01', d=5, t='09:00', h=2, ws=WD, cat='A. Website Maintenance', ses=DEV, pri='High', page='Whole site',
  name='Health check, backup check and update review (no updates applied)',
  desc='Confirm a fresh full backup exists in Hostinger, list available WordPress core, theme and plugin updates with changelog notes and compatibility risks, check PHP error log, uptime and Elementor form submissions. Delete test submission #16 only after Jayce confirms.',
  deliv='Maintenance report: backup date, update list with risk level, errors found, recommended update order.',
  deps='PM-01', appr=True, test='Backup existence verified; update list taken from WordPress, not guessed.', crit='Report delivered; nothing updated without approval.',
  role='Senior WordPress Developer and Website Maintenance Lead',
  steps=['Confirm the latest Hostinger backup date (ask Jayce if the panel is not reachable).', 'List available updates for WordPress core, the mod-media-dfw theme and each plugin (Elementor, PRO Elements, Rank Math, LiteSpeed Cache, Redirection, FluentSMTP, Insert Headers and Footers).', 'For each update note version jump, changelog highlights and risk (Low/Medium/High).', 'Check the PHP error log and browser console on Home, Dallas, Get Pricing and one blog post.', 'Check Elementor form submissions; ask Jayce before deleting test submission #16.', 'Recommend an update order for DEV-07.'])
t(id='SEO-01', d=5, t='13:00', h=3, ws=WS, cat='A. Technical SEO', ses=SEO, pri='Critical', page='Whole site',
  name='Technical SEO crawl and audit',
  desc='Crawl every URL: status codes, indexability, canonicals, robots.txt, XML sitemaps, redirects from the old site, broken links, duplicate titles/descriptions, H1s, orphan pages, schema validity, mobile usability.',
  deliv='Technical SEO Audit tab filled (one row per issue, severity, recommended fix, assigned session).',
  deps='PM-01', appr=False, test='Every issue reproduced with a URL and evidence.', crit='Audit tab complete and prioritised; no fixes made in this task.',
  role='Senior Technical SEO Specialist',
  steps=['Crawl https://modmediadfw.com (Screaming Frog if available, otherwise a script crawl of the sitemaps plus internal links).', 'Check robots.txt, sitemap_index.xml and that every sitemap URL returns 200 and is indexable.', 'Check canonical tags, duplicate titles/meta descriptions, missing or multiple H1s.', 'Test the Redirection plugin rules for old-site URLs (200 or single 301 to the right page).', 'Find broken internal/external links and orphan pages.', 'Validate JSON-LD on every template (LocalBusiness, WebPage, BlogPosting, FAQPage, BreadcrumbList).', 'Add each issue to the Technical SEO Audit tab with severity (Critical/High/Medium/Low), evidence and a fix.'])
t(id='DEV-02', d=6, t='09:00', h=2, ws=WD, cat='C. Speed Optimization', ses=DEV, pri='High', page='22 pages',
  name='Speed baseline: Lighthouse mobile and desktop (median of 3)',
  desc='Measure every page before changing anything: performance, LCP, FCP, TBT, CLS, page weight. Median of 3 runs because single runs vary.',
  deliv='Speed table (page, mobile and desktop scores, LCP, TBT, CLS) in Notes / KPI Tracker; Lighthouse JSON saved.',
  deps='DEV-01', appr=False, test='3 runs per page; median reported; test conditions noted.', crit='Baseline recorded for all pages.',
  role='Website Performance Optimization Specialist',
  steps=['Run Lighthouse (or PageSpeed Insights when its quota allows) 3 times per page, mobile and desktop.', 'Record the median performance score, LCP, FCP, TBT, CLS and total bytes.', 'List the top render-blocking files and the largest downloads per template.', 'Compare with the Dec 28 lab results (Home 74, Dallas 76–78, Daily 80, Cost 81, Lawyer 83).', 'Write results into the KPI Tracker Baseline notes.'])
t(id='DEV-03', d=6, t='14:00', h=2, ws=WD, cat='C. Speed Optimization', ses=DEV, pri='High', page='Whole site (LiteSpeed Cache)',
  name='LiteSpeed: CSS Combine + JS Defer (jQuery excluded) – with Jayce in WP admin',
  desc='Fix the render-blocking CSS/jQuery found on Dec 28. Jayce changes the settings in WordPress admin (not reachable by API); the session guides, then re-tests.',
  deliv='Settings changed, before/after Lighthouse numbers, rollback steps written.',
  deps='DEV-01, DEV-02', appr=True, test='Menus, carousels, ad builder, campaign planner, video, quote form and lightbox all work on phone and desktop after the change.', crit='Mobile performance improved with zero broken features; otherwise rolled back.',
  role='Website Performance Optimization Specialist',
  steps=['Confirm a backup exists from today.', 'Guide Jayce: LiteSpeed Cache → Page Optimization → CSS Settings → CSS Combine ON; JS Settings → JS Defer ON, add jquery.min.js and jquery-migrate to the JS Defer exclude list. Save and purge all.', 'Re-run Lighthouse on Home, Dallas and Daily (median of 3).', 'Test every interactive feature on phone and desktop; check the console for errors.', 'If anything breaks, switch the setting back off and purge; record what broke.'])
t(id='SEO-02', d=6, t='16:30', h=1, ws=WS, cat='A. Technical SEO', ses=SEO, pri='High', page='/llms.txt + new/updated URLs',
  name='Fix llms.txt and request indexing for new and updated pages',
  desc='The static llms.txt (Hostinger Tools plugin, lists only "Hello world!") blocks Rank Math\'s generated file. Jayce deletes the static file; then request indexing in Search Console for the Dec 26 posts and Dec 28 updates.',
  deliv='/llms.txt shows the Rank Math list; indexing requested for listed URLs.',
  deps='PM-01', appr=True, test='/llms.txt returns the Rank Math version; URL Inspection shows "Indexing requested".', crit='Both done and verified.',
  role='Senior Technical SEO Specialist',
  steps=['Ask Jayce to delete llms.txt from the site root in Hostinger File Manager (after downloading a copy).', 'Purge LiteSpeed cache and confirm https://modmediadfw.com/llms.txt now starts with "Generated by Rank Math SEO".', 'In Search Console URL Inspection, request indexing for /lawyer-billboards/, /dallas-trade-shows/, the Home page and the 3 refreshed posts.', 'Record the date for each URL in Notes.'])
t(id='SEO-03', d=7, t='09:00', h=4, ws=WS, cat='B. On-Page SEO', ses=SEO, pri='High', page='Houston, Austin, San Antonio pages', kw='houston billboards / austin billboards / san antonio billboards', intent='Commercial (local)',
  name='City pages part 1: Houston, Austin, San Antonio – "[city] billboards" content (draft)',
  desc='Google already shows these pages on pages 2–3. Add a section "Billboards in [City]: static or mobile?" and 2 FAQs per page using the exact searches. Draft for approval.',
  deliv='Draft copy for 3 pages (section + 2 FAQs each) shown to Jayce.',
  deps='SEO-01', appr=True, test='No prices, no word "route", only confirmed facts; local details checked.', crit='Draft approved by Jayce.',
  role='Senior On-Page SEO Specialist',
  steps=['Read the current Houston, Austin and San Antonio pages.', 'Write a 120–180 word section per page titled "Billboards in [City]: static or mobile?" using "[city] billboards" and "billboard advertising [city]" naturally.', 'Write 2 new FAQs per page answering real searches (e.g. "Can I rent a billboard truck in [City]?").', 'Use only facts in CLIENT-RULES.md; local places must be real and already safe to mention.', 'Present the drafts to Jayce; do not edit the live pages in this task.'])
t(id='DEV-04', d=7, t='14:00', h=2, ws=WD, cat='E. Quality Assurance', ses=DEV, pri='High', page='Whole site',
  name='Full QA after the speed change (desktop, phone, tablet, 3 browsers)',
  desc='Cross-browser and device QA after DEV-03: Chromium, Firefox, WebKit; phone, tablet, desktop; navigation, forms (no live submissions without OK), links, images, layout.',
  deliv='QA checklist with pass/fail and screenshots of any problem.',
  deps='DEV-03', appr=False, test='Every page checked at 390, 768 and 1440 px in 3 browser engines.', crit='All checks pass or issues logged in the Technical SEO Audit tab.',
  role='Website Quality Assurance Manager',
  steps=['Use Playwright to load all 22 pages and 10 posts in Chromium, Firefox and WebKit at 390, 768 and 1440 px.', 'Check for console errors, horizontal overflow, broken images and failed requests.', 'Click the main menu, Cities menu, mobile menu, carousels, accordion FAQs and lightbox.', 'Check the quote form validates fields (do not submit unless Jayce approves a test).', 'Log any issue with URL, browser, screenshot.'])
t(id='SEO-04', d=8, t='09:00', h=4, ws=WS, cat='B. On-Page SEO', ses=SEO, pri='High', page='Dallas, Fort Worth, Frisco & Plano pages', kw='dallas billboards / fort worth billboards / frisco billboards', intent='Commercial (local)',
  name='City pages part 2: Dallas, Fort Worth, Frisco & Plano (draft)',
  desc='Same as SEO-03 for the DFW pages. Dallas keeps its "Billboard Truck Dallas" title; Frisco is closest to page 1 (#11.8).',
  deliv='Draft copy for 3 pages shown to Jayce.',
  deps='SEO-01', appr=True, test='Same rules as SEO-03.', crit='Draft approved by Jayce.',
  role='Senior On-Page SEO Specialist',
  steps=['Read the current Dallas, Fort Worth and Frisco & Plano pages (check for Elementor edits made by others first).', 'Write a section and 2 FAQs per page using "[city] billboards" naturally.', 'For Frisco & Plano include "frisco billboards" and "plano billboards".', 'Keep the Dallas title as is; suggest only body additions.', 'Present drafts to Jayce.'])
t(id='SEO-05', d=4, t='13:30', h=3, ws=WS, cat='D. Content SEO', ses=SEO, pri='High', page='New post: /how-to-rent-a-billboard/', kw='rent a billboard (1,600/mo)', intent='Commercial / transactional',
  name='Article 1 draft: How to Rent a Billboard (static or mobile, step by step)',
  desc='Brief + full draft. Supporting: how to advertise on a billboard (70), billboard truck rental (50). Links to Daily, Dallas, Get Pricing.',
  deliv='Article saved as a WordPress draft + preview link for Jayce.',
  deps='None', appr=True, test='Client article format; FAQ section; internal links; images with alt text; no prices.', crit='Draft approved.',
  role='SEO Content Strategist and Writer',
  steps=['Run Keywords Everywhere (Jayce\'s account, US data) on the main keyword plus 20–30 related searches to confirm volumes and choose supporting keywords; note the credits used.', 'Check the top 5 Google results for "rent a billboard" for intent and gaps.', 'Write 1,500–2,000 words in the client format: key takeaways box, H2 sections, FAQ (H3/P pairs), CTA to /get-pricing/ ("we\'ll reply within the day").', 'Explain static vs mobile options and what to ask for in a quote, without any prices.', 'Link to /campaigns/daily/, /mobile-billboards-dallas/, /get-pricing/ and 1 related post.', 'Save as a WordPress draft (never published) and send Jayce the preview.'])
t(id='RP-02', d=8, t='16:00', h=1, ws=WM, cat='Weekly report', ses=RPT, pri='Medium', page='—',
  name='Weekly report – Week 1 (Jan 1–10)',
  desc='Fill the Weekly Reports row for Week 1 from the Task Tracker and real data.',
  deliv='Weekly Reports tab row 1 completed + short summary for Jayce.',
  deps='All Week 1 tasks', appr=False, test='Only documented progress; numbers sourced.', crit='Row complete.',
  role='SEO Reporting & Analytics Manager',
  steps=['Read Task Tracker statuses for Jan 1–10.', 'Fill achievements, blockers, recommendations and next-week priorities in the Weekly Reports tab.', 'Flag overdue tasks and their impact on Week 2.'])
t(id='PM-03', d=8, t='17:30', h=0.5, ws=WM, cat='Weekly review', ses=PM, pri='Medium', page='—',
  name='Weekly review and Week 2 schedule check',
  desc='Review the Week 1 report, move late tasks, confirm Week 2 workload.',
  deliv='Updated dates in the Task Tracker (if needed) and a note in Weekly Reports.',
  deps='RP-02', appr=False, test='No day has more than ~6 hours of scheduled work.', crit='Week 2 confirmed.',
  role='Senior Website Development & SEO Project Manager',
  steps=['Read the Week 1 report.', 'Reschedule late tasks and note the impact on dependent tasks.', 'Confirm Jamie\'s answers and unblock dependent tasks.'])

# ---------- WEEK 2 (Jan 11–17) ----------
t(id='SEO-06', d=11, t='09:00', h=3, ws=WS, cat='B. On-Page SEO', ses=SEO, pri='High', page='6 city pages', kw='[city] billboards', intent='Commercial (local)',
  name='Implement approved city page changes (6 pages)',
  desc='Add the approved sections and FAQs in Elementor (standard widgets), rebuild schema, purge cache, submit to IndexNow.',
  deliv='6 live pages updated; FAQ schema matches visible FAQs; URLs submitted.',
  deps='SEO-03, SEO-04 approved', appr=True, test='Phone + desktop screenshots; no overflow; FAQ schema count = visible FAQs; links 200.', crit='Live and verified.',
  role='Senior On-Page SEO Specialist and WordPress Implementer',
  steps=['Back up each page\'s Elementor data first.', 'Check whether anyone edited the page in Elementor since the last backup; if so, keep their edits.', 'Add the approved section and FAQs using the existing styles.', 'Run schema build/publish and purge the Elementor and LiteSpeed caches.', 'Verify live on phone and desktop; submit the 6 URLs to IndexNow (Rank Math).'])
t(id='SEO-07', d=11, t='13:30', h=3, ws=WS, cat='D. Content SEO', ses=SEO, pri='Medium', page='New post', kw='small business advertising ideas (260/mo)', intent='Informational',
  name='Article 2 draft: Small Business Advertising Ideas',
  desc='Supporting: creative marketing ideas (110), creative advertising ideas (90), local advertising ideas (20). Links: Daily, Weekly, city pages.',
  deliv='WordPress draft + preview for Jayce.', deps='None', appr=True, test='Client article format; no prices; facts confirmed.', crit='Draft approved.',
  role='SEO Content Strategist and Writer',
  steps=['Run Keywords Everywhere (Jayce\'s account, US data) on the main keyword plus 20–30 related searches to confirm volumes and choose supporting keywords; note the credits used.', 'Check the top results for intent.', 'Write 1,500–2,000 words with practical ideas where a mobile billboard is one option, not every idea.', 'FAQ section, CTA, 3+ internal links.', 'Save as draft; send preview.'])
t(id='SEO-08', d=12, t='09:00', h=1.5, ws=WS, cat='D. Content SEO', ses=SEO, pri='High', page='Article 1', kw='rent a billboard',
  intent='Commercial', name='Publish Article 1 + internal links + indexing',
  desc='Publish the approved article, add links to it from 3+ related pages, submit to IndexNow and request indexing.',
  deliv='Live URL in the Notes; 3+ inbound internal links.', deps='SEO-05 approved', appr=True,
  test='Live checks: title/meta, schema, images 200, phone layout, links 200.', crit='Live and verified.',
  role='SEO Content Strategist and WordPress Implementer',
  steps=['Publish only after Jayce\'s written OK.', 'Set Rank Math title, description, focus keyword; featured image with alt text.', 'Add contextual links from at least 3 related pages/posts.', 'Run schema build/publish; purge caches; IndexNow; request indexing in Search Console.', 'Verify on phone and desktop.'])
t(id='SEO-09', d=12, t='11:00', h=3, ws=WS, cat='D. Content SEO', ses=SEO, pri='High', page='New post', kw='billboard advertising companies (3,600/mo)', intent='Commercial investigation',
  name='Article 3 draft: Billboard Advertising Companies – How to Choose One in DFW',
  desc='Supporting: out of home advertising companies (3,600), advertising agencies dallas (1,000), mobile billboard companies. Fair to other companies; no prices.',
  deliv='WordPress draft + preview.', deps='None', appr=True, test='No claims about competitors that cannot be sourced.', crit='Draft approved.',
  role='SEO Content Strategist and Writer',
  steps=['Run Keywords Everywhere (Jayce\'s account, US data) on the main keyword plus 20–30 related searches to confirm volumes and choose supporting keywords; note the credits used.', 'Research the SERP and what buyers compare.', 'Write a buyer\'s checklist (types of companies, questions to ask, red flags) without naming competitors negatively.', 'Link to campaign pages, city pages and Get Pricing.', 'Save as draft; send preview.'])
t(id='DEV-05', d=12, t='15:00', h=2, ws=WD, cat='D. User Experience', ses=DEV, pri='Medium', page='Blog posts template',
  name='Fix approved audit items: blog "Read more" labels and agent accessibility',
  desc='Fix Lighthouse findings on posts: "Read more" aria-labels that don\'t start with the visible text, and the Agentic Browsing accessibility-tree warning (score 67), plus approved items from SEO-01.',
  deliv='Fixes live; Lighthouse accessibility 100 and Agentic Browsing 100 on posts.', deps='SEO-01', appr=True,
  test='Lighthouse before/after on 2 posts; no visual change.', crit='Scores verified.',
  role='Senior WordPress / Elementor Developer',
  steps=['Reproduce the two warnings on /lawyer-billboards/ and /mobile-billboard-truck-cost/.', 'Propose the smallest fix (Elementor Posts widget setting or the accessibility snippet 155) and get approval.', 'Back up the snippet/template, apply, purge caches.', 'Re-run Lighthouse; record before/after.'])
t(id='SEO-10', d=13, t='09:00', h=3, ws=WS, cat='D. Content SEO', ses=SEO, pri='Medium', page='New post', kw='transit advertising (720/mo)', intent='Informational',
  name='Article 4 draft: Transit Advertising – Types, Examples and Where Mobile Billboards Fit',
  desc='Supporting: types of billboards (210), types of outdoor advertising (90), traveling billboard (70), rolling billboard (50). Links: DOOH article, Home, Multi-City.',
  deliv='WordPress draft + preview.', deps='None', appr=True, test='Client format; sources cited for any statistic.', crit='Draft approved.',
  role='SEO Content Strategist and Writer',
  steps=['Run Keywords Everywhere (Jayce\'s account, US data) on the main keyword plus 20–30 related searches to confirm volumes and choose supporting keywords; note the credits used.', 'SERP review.', 'Write the guide with a types table and examples.', 'Link to /what-is-dooh-advertising/, Home and /campaigns/multi-city-agency/.', 'Save as draft; send preview.'])
t(id='DEV-06', d=13, t='22:00', h=2, ws=WD, cat='F. Deployment & Documentation', ses=DEV, pri='Critical', page='Old site URLs / redirects',
  name='Old site removal check (with Jamie, Texas morning)',
  desc='When the old site is removed (planned around Jan 13), confirm every old address still redirects correctly, the 404 log is clean and Search Console shows no new errors.',
  deliv='Redirect test results (old URL → status → final URL) and 404 log review.', deps='SEO-01', appr=True,
  test='Every redirect in the Redirection plugin tested live.', crit='No old URL returns 404.',
  role='Senior WordPress Developer and Technical SEO Specialist',
  steps=['Confirm with Jayce/Jamie that the old site has been removed and when.', 'Export the Redirection plugin rules and test each source URL live (status + final URL).', 'Review the Redirection 404 log for new misses; propose redirects for approval.', 'Check Search Console Pages report for new 404s in the following days.'])
t(id='SEO-11', d=14, t='09:00', h=3, ws=WS, cat='E. Local SEO', ses=SEO, pri='High', page='Google Business Profile',
  name='Google Business Profile review and optimization plan',
  desc='Requires Jamie\'s GBP access (PM-02). Review categories, services, description, photos, hours, service area, Q&A; plan weekly posts.',
  deliv='GBP audit + change list for approval; weekly post plan for Feb.', deps='PM-02 (GBP access)', appr=True,
  test='Name, address, phone identical to the website footer.', crit='Change list approved; approved changes made.',
  role='Local SEO Specialist',
  steps=['Confirm access (do not ask for passwords in chat; Jamie adds Jayce as a manager).', 'Audit categories, services, description, photos, service area and website link.', 'Write a change list; wait for approval.', 'Apply approved changes and record them.'])
t(id='SEO-12', d=14, t='14:00', h=2, ws=WS, cat='E. Local SEO', ses=SEO, pri='Medium', page='Citations',
  name='Local citations: Bing Places, Apple Business Connect, Yelp, Rockwall Chamber',
  desc='Check NAP consistency (name, address, phone) and website links; prepare submissions; needs Jamie\'s OK and logins where accounts exist.',
  deliv='Citation table (site → listed? → NAP correct? → action).', deps='PM-02', appr=True, test='NAP matches the website exactly.', crit='Table complete; approved listings submitted.',
  role='Local SEO Specialist',
  steps=['Search each directory for existing MOD Media listings.', 'Record NAP differences.', 'Prepare the exact business details to submit; get Jamie\'s OK.', 'Submit or update approved listings; record status.'])
t(id='DEV-13', d=14, t='16:30', h=1, ws=WD, cat='C. Speed Optimization', ses=DEV, pri='Low', page='Hostinger CDN',
  name='Hostinger CDN: evaluate (no change without approval)',
  desc='Decide whether Hostinger CDN helps after the LiteSpeed change; check compatibility with LiteSpeed Cache and the font fix.',
  deliv='Recommendation with expected benefit and risks.', deps='DEV-03', appr=True, test='Recommendation based on measured results.', crit='Decision recorded.',
  role='Website Performance Optimization Specialist',
  steps=['Review Hostinger CDN options for the plan.', 'Check known conflicts with LiteSpeed Cache.', 'Recommend enable / not now with reasons; wait for approval.'])
t(id='SEO-13', d=15, t='09:00', h=2, ws=WS, cat='D. Content SEO', ses=SEO, pri='High', page='Articles 2–4', kw='see articles', intent='Mixed',
  name='Publish Articles 2–4 + internal links + indexing',
  desc='Publish approved drafts, add 3+ internal links to each, IndexNow, request indexing.', deliv='3 live URLs in Notes.', deps='SEO-07, SEO-09, SEO-10 approved', appr=True,
  test='Live checks as SEO-08.', crit='All 3 live and verified.', role='SEO Content Strategist and WordPress Implementer',
  steps=['Publish only approved drafts.', 'Rank Math meta, featured image, alt text.', '3+ internal links each.', 'Schema build/publish, purge, IndexNow, request indexing.', 'Verify.'])
t(id='SEO-14', d=15, t='11:30', h=3, ws=WS, cat='C. Off-Page SEO', ses=SEO, pri='Medium', page='Backlink profile',
  name='Backlink profile and competitor backlink research',
  desc='Real backlink data from Search Console Links report (and any verified tool). Compare with 3 DFW mobile billboard competitors; list quality link opportunities (no paid or spammy links).',
  deliv='Backlink baseline + opportunity list (site, type, why relevant, contact route).', deps='PM-01', appr=False,
  test='Every link and opportunity verified by visiting it.', crit='List delivered.',
  role='Off-Page SEO Strategist',
  steps=['Export Search Console → Links (top linking sites, linked pages).', 'Identify 3 competitors ranking for "mobile billboard dallas"-type searches and review their public link sources.', 'List realistic opportunities: client sites, partners, Rockwall Chamber, local press, event organizers, directories that matter.', 'Exclude paid links, PBNs and spam.', 'Record the baseline in the KPI Tracker.'])
t(id='RP-03', d=15, t='16:00', h=1, ws=WM, cat='Weekly report', ses=RPT, pri='Medium', page='—', name='Weekly report – Week 2 (Jan 11–17)',
  desc='Fill the Week 2 row.', deliv='Weekly Reports row 2.', deps='Week 2 tasks', appr=False, test='Documented progress only.', crit='Row complete.',
  role='SEO Reporting & Analytics Manager', steps=['Read statuses.', 'Fill the row.', 'Flag delays.'])
t(id='PM-04', d=15, t='17:30', h=0.5, ws=WM, cat='Weekly review', ses=PM, pri='Medium', page='—', name='Weekly review and Week 3 schedule check',
  desc='Review Week 2, move late work, confirm Week 3.', deliv='Updated schedule.', deps='RP-03', appr=False, test='Workload realistic.', crit='Week 3 confirmed.',
  role='Senior Website Development & SEO Project Manager', steps=['Read report.', 'Reschedule.', 'Unblock.'])

# ---------- WEEK 3 (Jan 18–24) ----------
t(id='SEO-15', d=18, t='09:00', h=3, ws=WS, cat='D. Content SEO', ses=SEO, pri='Medium', page='New post', kw='apartment marketing ideas (210/mo)', intent='Informational',
  name='Article 5 draft: Apartment Marketing Ideas That Fill Units Faster',
  desc='Supporting: outreach marketing ideas for apartments (140), resident events (70). Client examples only if Jamie confirms they can be named.',
  deliv='WordPress draft + preview.', deps='None', appr=True, test='Client names only with confirmation.', crit='Draft approved.',
  role='SEO Content Strategist and Writer', steps=['SERP review.', 'Write the article.', 'Links: Frisco & Plano, Weekly.', 'Save draft; preview.'])
t(id='DEV-07', d=18, t='14:00', h=3, ws=WD, cat='A. Website Maintenance', ses=DEV, pri='High', page='Whole site',
  name='Apply approved updates (core, theme, plugins) – off-peak Texas night',
  desc='Taipei 2 PM = Texas midnight. Fresh backup first; one update at a time in the approved order; test after each. Also review application passwords and user accounts.',
  deliv='Update log (version before → after, test result); rollback notes.', deps='DEV-01 approved', appr=True,
  test='Key pages and features checked after each update.', crit='All approved updates applied with no breakage.',
  role='Senior WordPress Developer and Website Maintenance Lead',
  steps=['Run Keywords Everywhere (Jayce\'s account, US data) on the main keyword plus 20–30 related searches to confirm volumes and choose supporting keywords; note the credits used.', 'Confirm a backup from today.', 'Use Hostinger staging if available; otherwise update production one item at a time.', 'After each update: load Home, Dallas, Get Pricing, one post; check console and the quote form page.', 'Stop and roll back if anything breaks.', 'Review application passwords and admin users; list any to remove for Jayce.'])
t(id='DEV-08', d=19, t='09:00', h=3, ws=WD, cat='E. Quality Assurance', ses=DEV, pri='High', page='Whole site', name='Post-update full QA',
  desc='Same checks as DEV-04 after the updates.', deliv='QA checklist.', deps='DEV-07', appr=False, test='3 engines × 3 widths.', crit='All pass.',
  role='Website Quality Assurance Manager', steps=['Re-run the DEV-04 Playwright checks.', 'Compare screenshots with DEV-04.', 'Log any issue.'])
t(id='SEO-16', d=19, t='13:00', h=3, ws=WS, cat='D. Content SEO', ses=SEO, pri='Medium', page='New post', kw='do billboards work (210/mo)', intent='Informational',
  name='Article 6 draft: Do Billboards Work? How Effective Billboard Advertising Is',
  desc='Supporting: how effective are billboards (170), advantages/benefits of billboards. Sourced figures only.', deliv='WordPress draft + preview.', deps='None', appr=True,
  test='Every statistic linked to its source.', crit='Draft approved.', role='SEO Content Strategist and Writer',
  steps=['Run Keywords Everywhere (Jayce\'s account, US data) on the main keyword plus 20–30 related searches to confirm volumes and choose supporting keywords; note the credits used.', 'SERP review.', 'Write with sourced data only.', 'Links: mobile vs static, DOOH, cost guide, Monthly.', 'Save draft; preview.'])
t(id='DEV-09', d=20, t='09:00', h=3, ws=WD, cat='D. User Experience', ses=DEV, pri='Medium', page='Top landing pages + Get Pricing',
  name='Conversion review: CTA placement and quote form usability',
  desc='Use GA4 quote_click/call_click by page to find where visitors act; review CTA placement and form usability on the top 5 landing pages; mockups for approval.',
  deliv='Recommendations with screenshots/mockups; nothing changed live.', deps='RP-01', appr=True, test='Based on real GA4 data.', crit='Recommendations approved or rejected.',
  role='Website UX and Conversion Optimization Specialist',
  steps=['Pull GA4 events by page (quote_click, call_click, text_click, generate_lead).', 'Review the top 5 landing pages on phone: first CTA position, sticky CTA, form length.', 'Write up to 5 changes with expected impact.', 'Present mockups; wait for approval before any change.'])
t(id='SEO-17', d=20, t='13:30', h=3, ws=WS, cat='D. Content SEO', ses=SEO, pri='Medium', page='New post', kw='real estate billboard (260/mo)', intent='Informational',
  name='Article 7 draft: Real Estate Billboard Ideas for Agents and Builders',
  desc='Supporting: real estate marketing ideas (390), billboard ideas for realtors (50). Link the Texas real estate advertising rules.', deliv='WordPress draft + preview.', deps='None', appr=True,
  test='Rules cited from official sources.', crit='Draft approved.', role='SEO Content Strategist and Writer',
  steps=['Run Keywords Everywhere (Jayce\'s account, US data) on the main keyword plus 20–30 related searches to confirm volumes and choose supporting keywords; note the credits used.', 'SERP review.', 'Write the article.', 'Links: Monthly, city pages.', 'Save draft; preview.'])
t(id='DEV-10', d=21, t='09:00', h=4, ws=WD, cat='B. Website Development', ses=DEV, pri='Medium', page='New page: case study 1',
  name='Case study page 1 (draft, built in Elementor)',
  desc='Only if Jamie has supplied the facts (PM-02): client, goal, cities, dates, photos/video, outcome, quote. Built with standard Elementor widgets in the site style; linked from Our Work after approval.',
  deliv='Draft page + preview link.', deps='PM-02 (case study facts)', appr=True, test='Phone/tablet/desktop; images WebP with alt text.', crit='Draft approved; published only with Jamie\'s OK.',
  role='Senior WordPress / Elementor Developer',
  steps=['Confirm the facts and permission to name the client.', 'Build the page as a draft using existing section styles.', 'Add CaseStudy-appropriate schema via schema.py (WebPage + ImageObject).', 'Send preview to Jayce.'])
t(id='SEO-18', d=21, t='14:00', h=2, ws=WS, cat='C. Off-Page SEO', ses=SEO, pri='Medium', page='Outreach',
  name='Link-building and digital PR outreach plan (drafts only)',
  desc='From SEO-14: pick the best 10 opportunities; write personalised outreach drafts (clients, partners, Rockwall Chamber, event organizers, local press).',
  deliv='Outreach list + email drafts for approval. Nothing sent without approval.', deps='SEO-14', appr=True, test='No paid links, no mass emails.', crit='Drafts approved.',
  role='Off-Page SEO Strategist',
  steps=['Choose 10 opportunities by relevance and authority.', 'Write a short, specific email for each.', 'Present to Jayce; send only approved emails (Texas business hours).'])
t(id='RP-04', d=22, t='09:00', h=2, ws=WM, cat='Rank tracking', ses=RPT, pri='High', page='Keyword Tracker',
  name='Mid-month rankings check (Search Console)', desc='Record January positions for all tracked keywords from Search Console (last 28 days).',
  deliv='Keyword Tracker "January ranking" and "Tracking date" filled.', deps='PM-01', appr=False, test='Positions copied from Search Console, not estimated.', crit='All rows filled or marked To Be Confirmed.',
  role='SEO Reporting & Analytics Manager',
  steps=['Search Console → Performance → Queries, last 28 days.', 'For each tracked keyword record average position and impressions.', 'Fill January ranking, Current position and Tracking date (2027-01-22).', 'Note big movers.'])
t(id='SEO-19', d=22, t='11:30', h=2, ws=WS, cat='D. Content SEO', ses=SEO, pri='High', page='Articles 5–7', kw='see articles', intent='Mixed',
  name='Publish Articles 5–7 + internal links + indexing', desc='Same process as SEO-13.', deliv='3 live URLs.', deps='SEO-15, SEO-16, SEO-17 approved', appr=True,
  test='Live checks.', crit='Live and verified.', role='SEO Content Strategist and WordPress Implementer',
  steps=['Publish approved drafts.', 'Meta, images, alt.', 'Internal links.', 'Schema, purge, IndexNow, request indexing.', 'Verify.'])
t(id='RP-05', d=22, t='16:00', h=1, ws=WM, cat='Weekly report', ses=RPT, pri='Medium', page='—', name='Weekly report – Week 3 (Jan 18–24)',
  desc='Fill the Week 3 row, including ranking movement from RP-04.', deliv='Weekly Reports row 3.', deps='Week 3 tasks', appr=False, test='Documented progress only.', crit='Row complete.',
  role='SEO Reporting & Analytics Manager', steps=['Read statuses.', 'Fill row with ranking movement.', 'Flag delays.'])
t(id='PM-05', d=22, t='17:30', h=0.5, ws=WM, cat='Weekly review', ses=PM, pri='Medium', page='—', name='Weekly review and Week 4 schedule check',
  desc='Review Week 3, confirm Week 4.', deliv='Updated schedule.', deps='RP-05', appr=False, test='Workload realistic.', crit='Week 4 confirmed.',
  role='Senior Website Development & SEO Project Manager', steps=['Read report.', 'Reschedule.', 'Unblock.'])

# ---------- WEEK 4 (Jan 25–31) ----------
t(id='SEO-20', d=25, t='09:00', h=3, ws=WS, cat='D. Content SEO', ses=SEO, pri='Medium', page='New post', kw='dental marketing ideas (140/mo)', intent='Informational',
  name='Article 8 draft: Dental and Medical Marketing Ideas', desc='Supporting: med spa marketing ideas (50). Healthcare ad rules respected.', deliv='WordPress draft + preview.', deps='None', appr=True,
  test='No medical claims.', crit='Draft approved.', role='SEO Content Strategist and Writer', steps=['SERP review.', 'Write.', 'Links: Weekly, Monthly, city pages.', 'Save draft; preview.'])
t(id='DEV-11', d=25, t='13:30', h=2, ws=WD, cat='C. Speed Optimization', ses=DEV, pri='High', page='22 pages',
  name='Speed re-test after January changes + Core Web Vitals',
  desc='Repeat DEV-02 (median of 3) and check the Search Console Core Web Vitals report.', deliv='Before/after table in KPI Tracker.', deps='DEV-03, DEV-07', appr=False,
  test='Same method as DEV-02.', crit='Results recorded.', role='Website Performance Optimization Specialist',
  steps=['Run Keywords Everywhere (Jayce\'s account, US data) on the main keyword plus 20–30 related searches to confirm volumes and choose supporting keywords; note the credits used.', 'Re-run Lighthouse 3× per page.', 'Record medians next to the DEV-02 baseline.', 'Read Search Console Core Web Vitals (mobile/desktop).', 'List remaining bottlenecks for February.'])
t(id='SEO-21', d=26, t='09:00', h=3, ws=WS, cat='D. Content SEO', ses=SEO, pri='Medium', page='New post', kw='brand activation (1,900/mo)', intent='Informational',
  name='Article 9 draft: Brand Activation Ideas and Examples', desc='Supporting: activation marketing (480), event activations (320), brand activation examples (170). Real MOD campaigns as examples only where confirmed.',
  deliv='WordPress draft + preview.', deps='None', appr=True, test='Confirmed examples only.', crit='Draft approved.', role='SEO Content Strategist and Writer',
  steps=['Run Keywords Everywhere (Jayce\'s account, US data) on the main keyword plus 20–30 related searches to confirm volumes and choose supporting keywords; note the credits used.', 'SERP review.', 'Write.', 'Links: guerrilla article, event guide, Multi-City, Our Work.', 'Save draft; preview.'])
t(id='SEO-22', d=26, t='13:30', h=2, ws=WS, cat='B. On-Page SEO', ses=SEO, pri='Medium', page='Pages with low CTR',
  name='CTR review: titles and descriptions for pages with impressions but few clicks',
  desc='Use 28-day Search Console data to find pages with high impressions and low CTR; propose new titles/descriptions (the Dec 28 changes are the comparison point).',
  deliv='Proposed title/description table for approval.', deps='RP-04', appr=True, test='Lengths: title ≤ 60, description 150–160 characters.', crit='Approved changes applied and logged.',
  role='Senior On-Page SEO Specialist',
  steps=['Export pages with impressions and CTR (28 days).', 'Compare with the Dec 28 title changes.', 'Propose new titles/descriptions only where justified.', 'Apply after approval via Rank Math; log old → new.'])
t(id='SEO-23', d=27, t='09:00', h=3, ws=WS, cat='D. Content SEO', ses=SEO, pri='Medium', page='New post', kw='restaurant advertising (1,300/mo)', intent='Informational',
  name='Article 10 draft: Restaurant Advertising Ideas', desc='Supporting: restaurant marketing ideas (210), restaurant advertisement examples (140), restaurant grand opening ideas (90).', deliv='WordPress draft + preview.', deps='None', appr=True,
  test='Confirmed examples only.', crit='Draft approved.', role='SEO Content Strategist and Writer', steps=['SERP review.', 'Write.', 'Links: event/grand opening guide, Daily, city pages.', 'Save draft; preview.'])
t(id='DEV-12', d=27, t='13:30', h=2, ws=WD, cat='D. User Experience', ses=DEV, pri='Medium', page='All pages',
  name='Accessibility and mobile usability pass', desc='Lighthouse accessibility on all pages and posts; tap targets, contrast, headings, alt text; fix approved items.', deliv='Accessibility table; fixes applied after approval.', deps='DEV-08', appr=True,
  test='Accessibility 100 target on all templates.', crit='Verified.', role='Website UX and Accessibility Specialist',
  steps=['Run Keywords Everywhere (Jayce\'s account, US data) on the main keyword plus 20–30 related searches to confirm volumes and choose supporting keywords; note the credits used.', 'Run Lighthouse accessibility on every URL.', 'List failures with element and fix.', 'Apply approved fixes; re-test.'])
t(id='SEO-24', d=28, t='09:00', h=3, ws=WS, cat='A. Technical SEO', ses=SEO, pri='High', page='Whole site',
  name='Verification re-crawl and schema validation', desc='Re-crawl to confirm January fixes; validate structured data on every template (Rich Results Test / Schema validator).', deliv='Technical SEO Audit tab: verification date + status per issue.', deps='SEO-01, DEV-05, DEV-06', appr=False,
  test='Every fixed issue re-tested.', crit='Audit tab statuses updated.', role='Senior Technical SEO Specialist',
  steps=['Repeat the SEO-01 crawl.', 'Mark each audit issue Verified or Still open.', 'Validate JSON-LD for Home, a city page, a campaign page, a post, FAQ.', 'Record new issues for February.'])
t(id='SEO-25', d=28, t='13:30', h=1.5, ws=WS, cat='F. SEO Monitoring', ses=SEO, pri='Low', page='AI answers',
  name='AI visibility check (ChatGPT, Google AI Overviews, Perplexity)', desc='Ask the same 5 questions as December and record whether MOD Media is mentioned or linked.', deliv='Answer log with screenshots/links.', deps='SEO-02', appr=False,
  test='Exact answers recorded, not summarised.', crit='Log complete.', role='SEO Monitoring Specialist',
  steps=['Use the 5 December questions (e.g. "best mobile billboard company in Dallas").', 'Record answers, citations and whether modmediadfw.com appears.', 'Compare with December.'])
t(id='PM-06', d=28, t='15:30', h=1.5, ws=WM, cat='Planning', ses=PM, pri='Medium', page='—', name='February priorities draft',
  desc='From January results and open items, draft the February plan (new file).', deliv='February priority list for Jayce.', deps='RP-04', appr=True, test='Based on actual January status.', crit='Approved by Jayce.',
  role='Senior Website Development & SEO Project Manager', steps=['List incomplete January tasks.', 'Add backup ideas (event marketing, car dealership, gym, cost guide if Jamie agrees).', 'Propose a February schedule.'])
t(id='SEO-26', d=29, t='09:00', h=2, ws=WS, cat='D. Content SEO', ses=SEO, pri='High', page='Articles 8–10', kw='see articles', intent='Mixed',
  name='Publish Articles 8–10 + internal links + indexing', desc='Same process as SEO-13.', deliv='3 live URLs.', deps='SEO-20, SEO-21, SEO-23 approved', appr=True,
  test='Live checks.', crit='Live and verified.', role='SEO Content Strategist and WordPress Implementer',
  steps=['Publish approved drafts.', 'Meta, images, alt.', 'Internal links.', 'Schema, purge, IndexNow, request indexing.', 'Verify.'])
t(id='RP-06', d=29, t='11:30', h=0.5, ws=WM, cat='Weekly report', ses=RPT, pri='Medium', page='—', name='Weekly report – Week 4 (Jan 25–31)',
  desc='Fill the Week 4 row (data to Jan 28; Search Console lags 2–3 days).', deliv='Weekly Reports row 4.', deps='Week 4 tasks', appr=False, test='Documented progress only.', crit='Row complete.',
  role='SEO Reporting & Analytics Manager', steps=['Read statuses.', 'Fill row.', 'Flag carry-overs.'])
t(id='RP-07', d=29, t='14:00', h=4, ws=WM, cat='Monthly report', ses=RPT, pri='Critical', page='—',
  name='January month-end report (draft for Jayce)',
  desc='Full monthly report: executive summary, development, maintenance, optimization results, technical/on-page/off-page/content SEO, keywords, organic traffic, completed and incomplete tasks, issues, achievements, challenges, recommendations, February priorities. Compared with the January KPIs.',
  deliv='Month-end report (Google Doc or page) + KPI Tracker "Actual" column filled. Final numbers refreshed Feb 2 when Search Console data is complete.', deps='All January tasks', appr=True,
  test='Every number sourced; no invented results.', crit='Approved by Jayce; ready for Jamie.',
  role='SEO Reporting & Analytics Manager',
  steps=['Pull Search Console (Jan 1–28), GA4 events, rankings, speed results, audit statuses.', 'Fill KPI Tracker Actual column and variance.', 'Write the report sections listed in the description.', 'Mark what is complete, incomplete and carried to February.', 'Send the draft to Jayce for approval.'])

# ---------- DAILY CHECKS (weekdays) ----------
import datetime
for day in range(4, 30):
    dt = datetime.date(2027, 1, day)
    if dt.weekday() < 5:
        t(id='D-%02d' % day, d=day, t='08:30', h=0.25, ws=WM, cat='Daily check', ses=RPT, pri='Medium', page='Whole site',
          name='Daily check: uptime, leads, errors',
          desc='15-minute check: site loads, new quote requests/calls (GA4), new Search Console errors, Redirection 404 log.',
          deliv='One-line status in Notes (OK or issue + link).', deps='None', appr=False, test='Real checks only.', crit='Status written.',
          role='SEO Reporting & Analytics Manager',
          steps=['Load Home, Get Pricing and one city page; confirm 200 and no console errors.', 'GA4 Realtime/yesterday: generate_lead, call_click, text_click, quote_click counts.', 'Search Console: new errors or manual actions.', 'Redirection 404 log: new entries.', 'Write a one-line status; escalate problems to the Parent session.'])
