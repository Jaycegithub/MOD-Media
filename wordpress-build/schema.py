"""Site schema (JSON-LD) for modmediadfw.com, replacing Rank Math's auto-generated schema.

Pages: one hidden Elementor HTML widget per page (id mmschema1) holding a single @graph.
Posts: one <script type="application/ld+json" id="mm-schema"> block at the end of the post content.
FAQPage markup is left to Elementor's FAQ accordions (pages) and the FAQ block made when a post
is published (posts), so it always matches the visible questions.

Run:  python3 schema.py build      -> writes schema_out.json (review it)
      python3 schema.py publish    -> patches pages and posts (backs up first)
Facts used are only those confirmed in CLIENT-RULES.md and shown on the site (footer NAP).
"""
import sys, json, re, html, os, urllib.request, ssl, datetime, random

sys.path.insert(0, os.environ.get("MM_SCRATCH", "/tmp/claude-0/s/531577770503/scratchpad"))
from wp import req  # credential is injected by the proxy, never stored here

B = "https://modmediadfw.com"
ORG = B + "/#organization"
SITE = B + "/#website"
LOGO = B + "/wp-content/uploads/2026/12/mod-media-logo-schema.png"
OG = B + "/wp-content/uploads/2026/12/mod-media-og-dallas-led-billboard-truck.jpg"
ctx = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")

def city(name, extra=None):
    c = {"@type": "City", "name": name, "containedInPlace": {"@type": "State", "name": "Texas"}}
    return c

AREAS = [city(n) for n in ["Dallas", "Fort Worth", "Arlington", "Frisco", "Plano", "Rockwall", "Rowlett",
                           "Houston", "Austin", "San Antonio"]] + [{"@type": "State", "name": "Texas"},
                                                                    {"@type": "Country", "name": "United States"}]

ORG_NODE = {
    "@type": "LocalBusiness",
    "@id": ORG,
    "name": "MOD Media",
    "url": B + "/",
    "logo": {"@type": "ImageObject", "@id": B + "/#logo", "url": LOGO, "width": 1200, "height": 260,
             "caption": "MOD Media"},
    "image": {"@id": B + "/#logo"},
    "description": "Family-owned mobile LED billboard truck advertising company based in Dallas–Fort Worth, "
                   "running daily, weekly, monthly and multi-city campaigns across Texas and nationwide.",
    "telephone": "+1-469-279-2511",
    "email": "info@modmediaads.com",
    "address": {"@type": "PostalAddress", "streetAddress": "181 County Line Road", "addressLocality": "Rockwall",
                "addressRegion": "TX", "postalCode": "75032", "addressCountry": "US"},
    "foundingDate": "2022",
    "areaServed": AREAS,
    "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "telephone": "+1-469-279-2511",
                     "email": "info@modmediaads.com", "areaServed": "US", "availableLanguage": "English"},
    "sameAs": ["https://www.facebook.com/profile.php?id=100088542497714", "https://www.instagram.com/modmediaadsllc/"],
    "knowsAbout": ["Mobile billboard advertising", "LED billboard trucks", "Digital out-of-home advertising",
                   "Event marketing", "Political campaign advertising"],
}
SITE_NODE = {"@type": "WebSite", "@id": SITE, "url": B + "/", "name": "MOD Media", "publisher": {"@id": ORG},
             "inLanguage": "en-US"}

SERVICE_TYPE = "Mobile LED billboard truck advertising"
VIDEOS = {  # media id -> (duration seconds, upload date)
    "mod-media-led-truck-highlights": 35, "mod-media-led-truck-game-night-crowd": 5,
    "mod-media-led-truck-dallas-skyline": 12, "mod-media-khaite-led-truck-new-york-city": 12,
    "mod-media-led-truck-the-den-poker-rowlett": 19,
}

# slug -> (page type, breadcrumb trail [(name, path)], extra)
CAMP = ("Campaigns", "/campaigns/")
PAGES = {
    "home": ("WebPage", [], {}),
    "campaigns": ("CollectionPage", [CAMP], {"services": ["daily", "weekly", "monthly", "multi-city-agency"]}),
    "daily": ("WebPage", [CAMP, ("Daily Campaigns", "/campaigns/daily/")], {"service": "Daily LED billboard truck campaigns"}),
    "weekly": ("WebPage", [CAMP, ("Weekly Campaigns", "/campaigns/weekly/")], {"service": "Weekly LED billboard truck campaigns"}),
    "monthly": ("WebPage", [CAMP, ("Monthly Campaigns", "/campaigns/monthly/")], {"service": "Monthly LED billboard truck campaigns"}),
    "multi-city-agency": ("WebPage", [CAMP, ("Multi-City & Agency", "/campaigns/multi-city-agency/")], {"service": "Multi-city and agency mobile billboard campaigns"}),
    "mobile-billboards-dallas": ("WebPage", [("Dallas", "/mobile-billboards-dallas/")], {"cities": ["Dallas"]}),
    "mobile-billboards-fort-worth": ("WebPage", [("Fort Worth", "/mobile-billboards-fort-worth/")], {"cities": ["Fort Worth"]}),
    "mobile-billboards-arlington": ("WebPage", [("Arlington", "/mobile-billboards-arlington/")], {"cities": ["Arlington"]}),
    "mobile-billboards-frisco-plano": ("WebPage", [("Frisco & Plano", "/mobile-billboards-frisco-plano/")], {"cities": ["Frisco", "Plano"]}),
    "mobile-billboards-rockwall-rowlett": ("WebPage", [("Rockwall & Rowlett", "/mobile-billboards-rockwall-rowlett/")], {"cities": ["Rockwall", "Rowlett"]}),
    "mobile-billboards-houston": ("WebPage", [("Houston", "/mobile-billboards-houston/")], {"cities": ["Houston"]}),
    "mobile-billboards-austin": ("WebPage", [("Austin", "/mobile-billboards-austin/")], {"cities": ["Austin"]}),
    "mobile-billboards-san-antonio": ("WebPage", [("San Antonio", "/mobile-billboards-san-antonio/")], {"cities": ["San Antonio"]}),
    "our-work": ("CollectionPage", [("Our Work", "/our-work/")], {}),
    "about": ("AboutPage", [("About", "/about/")], {}),
    "get-pricing": ("ContactPage", [("Get Pricing", "/get-pricing/")], {}),
    "faq": ("WebPage", [("FAQ", "/faq/")], {}),
    "blog": ("CollectionPage", [("Blog", "/blog/")], {}),
    "privacy-policy": ("WebPage", [("Privacy Policy", "/privacy-policy/")], {}),
    "terms": ("WebPage", [("Terms of Use", "/terms/")], {}),
    "thank-you": ("WebPage", [("Thank You", "/thank-you/")], {}),
}

def fetch(url):
    r = urllib.request.Request(url + ("&" if "?" in url else "?") + "nc=schema%d" % random.randint(1, 10**9), headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(r, context=ctx, timeout=40).read().decode("utf-8", "replace")

def head_info(h):
    g = lambda pat: (lambda m: html.unescape(m.group(1)) if m else None)(re.search(pat, h, re.S))
    return {"title": g(r"<title>(.*?)</title>"), "desc": g(r'<meta name="description" content="([^"]*)"'),
            "og": g(r'<meta property="og:image" content="([^"]*)"'),
            "ogw": g(r'<meta property="og:image:width" content="([^"]*)"'),
            "ogh": g(r'<meta property="og:image:height" content="([^"]*)"')}

def videos_in(h):
    out = []
    for tag in re.findall(r"<video[^>]*>.*?</video>", h, re.S):
        src = re.search(r'src="([^"]+\.mp4)"', tag)
        if not src: continue
        poster = re.search(r'poster="([^"]+)"', tag); label = re.search(r'aria-label="([^"]+)"', tag)
        out.append((src.group(1), poster.group(1) if poster else None, html.unescape(label.group(1)) if label else None))
    return out

def crumbs(url, trail):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": B + "/"}]
    for i, (n, p) in enumerate(trail, 2):
        items.append({"@type": "ListItem", "position": i, "name": n, "item": B + p})
    return {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": items}

def iso(d): return d if d.endswith("Z") or "+" in d else d + "+00:00"

def video_nodes(h, url, media):
    nodes = []
    for i, (src, poster, label) in enumerate(videos_in(h)):
        src = src if src.startswith("http") else "https:" + src
        stem = src.rsplit("/", 1)[1][:-4]
        m = media.get(stem)
        if not m or not poster: continue
        nodes.append({"@type": "VideoObject", "@id": url + "#video-%d" % (i + 1),
                      "name": label or m["title"], "description": (label or m["title"]) + ". Short clip of a MOD Media LED billboard truck campaign.",
                      "thumbnailUrl": poster if poster.startswith("http") else "https:" + poster,
                      "contentUrl": src, "uploadDate": iso(m["date"]), "duration": "PT%dS" % VIDEOS.get(stem, m["len"] or 0),
                      "publisher": {"@id": ORG}, "inLanguage": "en-US"})
    return nodes

def build_page(slug, p, media, link):
    ptype, trail, extra = PAGES[slug]
    url = link
    h = fetch(url); hi = head_info(h)
    wp_id = url + "#webpage"
    img = None
    if hi["og"]:
        img = {"@type": "ImageObject", "@id": url + "#primaryimage", "url": hi["og"]}
        if hi["ogw"]: img["width"] = int(hi["ogw"]); img["height"] = int(hi["ogh"])
    page = {"@type": ptype, "@id": wp_id, "url": url, "name": hi["title"], "description": hi["desc"],
            "isPartOf": {"@id": SITE}, "about": {"@id": ORG}, "inLanguage": "en-US",
            "datePublished": iso(p["date_gmt"]), "dateModified": iso(p["modified_gmt"])}
    graph = [ORG_NODE, SITE_NODE]
    if img: page["primaryImageOfPage"] = {"@id": img["@id"]}; graph.append(img)
    if trail: page["breadcrumb"] = {"@id": url + "#breadcrumb"}; graph.append(crumbs(url, trail))
    if slug == "about": page["mainEntity"] = {"@id": ORG}
    if "service" in extra or "cities" in extra:
        svc = {"@type": "Service", "@id": url + "#service", "serviceType": SERVICE_TYPE, "provider": {"@id": ORG},
               "url": url, "description": hi["desc"]}
        if "service" in extra:
            svc["name"] = extra["service"]; svc["areaServed"] = AREAS
        else:
            names = extra["cities"]
            svc["name"] = "Mobile LED billboard trucks in " + " and ".join(names) + ", Texas"
            svc["areaServed"] = [city(n) for n in names]
        page["mainEntity"] = {"@id": svc["@id"]}
        graph.append(svc)
    if "services" in extra:
        page["mainEntity"] = {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": B + "/campaigns/%s/" % s} for i, s in enumerate(extra["services"])]}
    vids = video_nodes(h, url, media)
    graph += vids
    if vids: page["video"] = [{"@id": v["@id"]} for v in vids]
    graph.insert(2, page)
    return {"@context": "https://schema.org", "@graph": graph}

def build_post(p, media_by_id, h):
    url = p["link"]; hi = head_info(h)
    text = re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", "", p["content"]["raw"], flags=re.S))
    fm = media_by_id.get(p["featured_media"])
    img = {"@type": "ImageObject", "@id": url + "#primaryimage", "url": fm["url"], "width": fm["w"], "height": fm["h"]} if fm else None
    page = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": hi["title"], "description": hi["desc"],
            "isPartOf": {"@id": SITE}, "breadcrumb": {"@id": url + "#breadcrumb"}, "inLanguage": "en-US",
            "datePublished": iso(p["date_gmt"]), "dateModified": iso(p["modified_gmt"])}
    title = html.unescape(p["title"]["raw"])
    art = {"@type": "BlogPosting", "@id": url + "#article", "headline": title[:110], "description": html.unescape(p["excerpt"]["raw"]),
           "author": {"@type": "Organization", "@id": ORG, "name": "MOD Media", "url": B + "/about/"},
           "publisher": {"@id": ORG}, "datePublished": iso(p["date_gmt"]), "dateModified": iso(p["modified_gmt"]),
           "mainEntityOfPage": {"@id": url + "#webpage"}, "isPartOf": {"@id": B + "/blog/#webpage"},
           "articleSection": "Mobile Billboard Guides", "wordCount": len(text.split()), "inLanguage": "en-US"}
    graph = [ORG_NODE, SITE_NODE, page, art, crumbs(url, [("Blog", "/blog/"), (title, url.replace(B, ""))])]
    if img:
        page["primaryImageOfPage"] = {"@id": img["@id"]}; art["image"] = {"@id": img["@id"]}; graph.append(img)
    return {"@context": "https://schema.org", "@graph": graph}

def load():
    st, pages = req("GET", "/wp/v2/pages?per_page=100&context=edit&_fields=id,slug,link,date_gmt,modified_gmt,meta")
    st, posts = req("GET", "/wp/v2/posts?per_page=100&status=publish&context=edit&_fields=id,slug,link,title,excerpt,content,date_gmt,modified_gmt,featured_media")
    st, vids = req("GET", "/wp/v2/media?per_page=100&mime_type=video/mp4&_fields=id,slug,date_gmt,title,media_details")
    media = {v["slug"]: {"date": v["date_gmt"], "title": html.unescape(v["title"]["rendered"]), "len": v["media_details"].get("length")} for v in vids}
    ids = ",".join(str(p["featured_media"]) for p in posts if p["featured_media"])
    st, imgs = req("GET", "/wp/v2/media?per_page=100&include=%s&_fields=id,source_url,media_details" % ids)
    mb = {m["id"]: {"url": m["source_url"], "w": m["media_details"].get("width"), "h": m["media_details"].get("height")} for m in imgs}
    return pages, posts, media, mb

if __name__ == "__main__" and (len(sys.argv) < 2 or sys.argv[1] == "build"):
    pages, posts, media, mb = load()
    out = {"pages": {}, "posts": {}}
    for p in pages:
        if p["slug"] in PAGES:
            out["pages"][p["slug"]] = {"id": p["id"], "schema": build_page(p["slug"], p, media, p["link"])}
    for p in posts:
        out["posts"][p["slug"]] = {"id": p["id"], "schema": build_post(p, mb, fetch(p["link"]))}
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema_out.json"), "w"), indent=1, ensure_ascii=False)
    print(len(out["pages"]), "pages,", len(out["posts"]), "posts")


# ---------------------------------------------------------------- publish
SCHEMA_WIDGET_ID = "mmschema1"

def faq_from_content(c):
    parts = re.split(r"<h2>[^<]*(?:FAQ|[Ff]requently asked questions)[^<]*</h2>", c)
    if len(parts) < 2: return None
    qs = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", parts[1], re.S)
    if not qs: return None
    clean = lambda s: html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": clean(q),
            "acceptedAnswer": {"@type": "Answer", "text": clean(a)}} for q, a in qs]}

def script(obj, sid=None):
    return '<script type="application/ld+json"%s>%s</script>' % (' id="%s"' % sid if sid else "",
                                                                   json.dumps(obj, ensure_ascii=False).replace("</", "<\\/"))

def publish(out, bak_dir):
    os.makedirs(bak_dir, exist_ok=True)
    for slug, v in out["pages"].items():
        st, p = req("GET", "/wp/v2/pages/%d?context=edit&_fields=id,meta,modified_gmt" % v["id"])
        raw = p["meta"]["_elementor_data"]
        bf = os.path.join(bak_dir, "page_%d_before_schema.json" % v["id"])
        if not os.path.exists(bf): open(bf, "w").write(raw)
        data = json.loads(raw)
        def strip(n):  # remove an earlier copy of our widget
            if isinstance(n, list):
                n[:] = [x for x in n if not (isinstance(x, dict) and x.get("id") == SCHEMA_WIDGET_ID)]
                for x in n: strip(x)
            elif isinstance(n, dict): strip(n.get("elements", []))
        strip(data)
        widget = {"id": SCHEMA_WIDGET_ID, "elType": "widget", "widgetType": "html", "elements": [],
                  "settings": {"html": script(v["schema"]), "_title": "Schema (JSON-LD)",
                               "hide_desktop": "hidden-desktop", "hide_tablet": "hidden-tablet", "hide_mobile": "hidden-mobile"}}
        data[-1].setdefault("elements", []).append(widget)
        st, r = req("POST", "/wp/v2/pages/%d" % v["id"], {"meta": {"_elementor_data": json.dumps(data, ensure_ascii=False)}})
        print("page", slug, st)
    for slug, v in out["posts"].items():
        st, p = req("GET", "/wp/v2/posts/%d?context=edit&_fields=id,content" % v["id"])
        c = p["content"]["raw"]
        bf = os.path.join(bak_dir, "post_%d_before_schema.html" % v["id"])
        if not os.path.exists(bf): open(bf, "w").write(c)
        c = re.sub(r'\n?<script type="application/ld\+json" id="mm-schema">.*?</script>', "", c, flags=re.S)
        graph = dict(v["schema"])
        if '"FAQPage"' not in c and '"@type": "FAQPage"' not in c:
            faq = faq_from_content(c)
            if faq:
                faq["@id"] = graph["@graph"][2]["url"] + "#faq"
                graph = {"@context": graph["@context"], "@graph": graph["@graph"] + [faq]}
        c = c.rstrip() + "\n" + script(graph, "mm-schema")
        st, r = req("POST", "/wp/v2/posts/%d" % v["id"], {"content": c})
        print("post", slug, st)

if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "publish":
    out = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema_out.json")))
    publish(out, os.path.join(os.environ.get("MM_SCRATCH", "/tmp/claude-0/s/531577770503/scratchpad"), "bak", "schema_dec22"))
