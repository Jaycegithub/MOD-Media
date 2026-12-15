"""Blog post template v2 (Theme Builder: single post, template id 67).
Dec 15: more space under the header, sidebar with table of contents and a sticky quote card,
share buttons, an About MOD Media box, previous/next links, related articles and a closing call to action.
Writes post_template.json; publish with: python3 post_template.py --publish (needs the scratchpad wp.py)."""
import json, sys
import build2 as B
from build2 import H, Wd, con, row, grid, eyebrow, h2, button, custom_type, px, CU, box, gap, LINE, nid

LIVE = "https://modmediadfw.com"
CARD, TEXT, MUTED, BODY, CYAN = "#0F1529", "#EEF2FB", "#9AA6C2", "#C8D1E6", "#2EE6F0"

def card(children, **s):
    s.setdefault("padding", box(26)); s.setdefault("padding_mobile", box(22))
    return con(children, background_background="classic", background_color=CARD, border_border="solid",
               border_width=box(1), border_color=LINE, border_radius=box(18), **s)

def small_title(t, mb=14):
    return H(t, 'div', None, TEXT, mb=mb, **custom_type('Plus Jakarta Sans', 800, 17, 1.3))

def toc(**x):
    return Wd("table-of-contents", title="In this article", html_tag="div", headings_by_tags=["h2"], container=".mm-prose",
              marker_view="numbers", minimize_box="yes", no_headings_message="",
              background_color=CARD, border_color=LINE, border_width=px(1), border_radius=px(18), padding=px(24),
              header_background_color=CARD, header_text_color=TEXT, header_separator_width=px(1),
              toggle_button_color=CYAN, item_text_color_normal=BODY, item_text_color_hover=CYAN, item_text_color_active=CYAN,
              marker_color=CYAN, **custom_type('Plus Jakarta Sans', 800, 17, 1.3, pre='header_typography'),
              **custom_type('Inter', 500, 15, 1.5, pre='item_typography'), **x)

# ---------- 1. Header: breadcrumb, title, summary, details ----------
crumbs = row([
    H('<a href="/">Home</a>', 'div', None, MUTED, **custom_type('Inter', 500, 14, 1.4)),
    H('/', 'div', None, "#5B6787", **custom_type('Inter', 500, 14, 1.4)),
    H('<a href="/blog/">Blog</a>', 'div', None, MUTED, **custom_type('Inter', 500, 14, 1.4)),
    H('/', 'div', None, "#5B6787", **custom_type('Inter', 500, 14, 1.4)),
    Wd("post-info", view="inline", icon_list=[{"_id": nid(), "type": "terms", "taxonomy": "category", "link": "yes",
                                               "selected_icon": {"value": "", "library": ""}}],
       text_color=CYAN, **custom_type('Inter', 600, 14, 1.4, pre='icon_typography')),
], g=10, wrap=True, margin=box(0, 0, 26, 0), css_classes="mm-crumbs")

HEADER = con([
    crumbs,
    Wd("theme-post-title", header_size="h1", title_color=TEXT, align="left",
       __dynamic__={"title": '[elementor-tag id="mmpt002" name="post-title" settings="%7B%7D"]'},
       typography_typography="globals", __globals__={"typography_typography": "globals/typography?id=section_h2"},
       _element_width="initial", _element_custom_width=px(900)),
    Wd("theme-post-excerpt", text_color=BODY, __dynamic__={"excerpt": '[elementor-tag id="mmex002" name="post-excerpt" settings="%7B%7D"]'},
       _margin=box(20, 0, 0, 0), _element_width="initial", _element_custom_width=px(760), **custom_type('Inter', 400, 19, 1.6)),
    Wd("post-info", view="inline", icon_list=[
        {"_id": nid(), "type": "custom", "custom_text": "By MOD Media", "selected_icon": {"value": "far fa-user", "library": "fa-regular"}},
        {"_id": nid(), "type": "date", "selected_icon": {"value": "far fa-calendar", "library": "fa-regular"}},
        {"_id": nid(), "type": "custom", "custom_text": "Dallas–Fort Worth, Texas", "selected_icon": {"value": "fas fa-map-marker-alt", "library": "fa-solid"}}],
       icon_color=CYAN, text_color=MUTED, space_between=px(26), _margin=box(28, 0, 0, 0), css_classes="mm-pmeta",
       **custom_type('Inter', 500, 14, 1.6, pre='icon_typography')),
], content_width="boxed", _title="Post header", css_classes="mm-hero", padding=box(72, 20, 72, 20), padding_mobile=box(56, 20, 52, 20),
   background_background="classic", background_color="#06080F", overflow="hidden",
   border_border="solid", border_width=box(0, 0, 1, 0), border_color=LINE)

# ---------- 2. Article + sidebar ----------
share = row([
    H("Share this article", 'div', None, TEXT, **custom_type('Plus Jakarta Sans', 800, 16, 1.3)),
    Wd("share-buttons", share_buttons=[{"_id": nid(), "button": b} for b in ("facebook", "linkedin", "x-twitter", "email")],
       view="icon", skin="framed", shape="circle", columns="0", alignment="left", color_source="custom",
       primary_color=CYAN, secondary_color=CYAN, button_size=px(0.9), icon_size=px(1.6, 'em'), column_gap=px(10)),
], g=18, justify="space-between", wrap=True, margin=box(48, 0, 0, 0), padding=box(22, 0, 22, 0),
   border_border="solid", border_width=box(1, 0, 1, 0), border_color=LINE, css_classes="mm-pshare", _title="Share")

about = card([
    row([
        Wd("image", image={"id": 31, "url": f"{LIVE}/wp-content/uploads/2026/11/mod-media-icon.png", "alt": "MOD Media", "source": "library"},
           image_size="full", width=px(56), _element_width="initial", css_classes="mm-pabout-logo"),
        con([
            H("About MOD Media", 'div', None, TEXT, **custom_type('Plus Jakarta Sans', 800, 18, 1.3)),
            H("MOD Media runs mobile LED billboard truck campaigns from Rockwall, Texas, across Dallas–Fort Worth, Texas and nationwide. "
              "Every campaign includes the truck and a professional driver.", 'p', None, MUTED, mt=6, **custom_type('Inter', 400, 15, 1.6)),
            H('<a href="/about/">More about us →</a>', 'div', None, CYAN, mt=10, **custom_type('Inter', 700, 14, 1.4)),
        ], _element_width="initial", flex_grow=1, _flex_size="grow"),
    ], g=18, align="flex-start"),
], margin=box(32, 0, 0, 0), _title="About MOD Media")

nav = Wd("post-navigation", show_label="yes", prev_label="Previous article", next_label="Next article", show_arrow="yes",
         arrow="fa fa-angle-left", show_title="yes", show_borders="", label_color=MUTED, title_color=TEXT, title_hover_color=CYAN,
         arrow_color=CYAN, _margin=box(36, 0, 0, 0), css_classes="mm-pnav",
         **custom_type('Inter', 600, 13, 1.4, pre='label_typography'), **custom_type('Plus Jakarta Sans', 700, 16, 1.4, pre='title_typography'))

MAIN = con([
    Wd("theme-post-featured-image", image_size="large", css_classes="mm-pfeat",
       __dynamic__={"image": '[elementor-tag id="mmfi002" name="post-featured-image" settings="%7B%7D"]'},
       width=px(100, '%'), height=px(440), height_mobile=px(230), object_fit="cover",
       image_border_radius=box(20), _title="Featured image"),
    toc(_margin=box(32, 0, 0, 0), hide_desktop="hidden-desktop", _title="Table of contents (tablet and phone)"),
    Wd("theme-post-content", text_color=BODY, css_classes="mm-prose", _margin=box(40, 0, 0, 0), **custom_type('Inter', 400, 17, 1.75)),
    share, about, nav,
], css_classes="mm-pmain", _title="Article")

quote_card = con([
    eyebrow("Free quote", mb=12),
    H("Plan your LED truck campaign", 'div', None, TEXT, **custom_type('Plus Jakarta Sans', 800, 22, 1.25)),
    H("Tell us your dates, city and goal, and we'll send pricing for your campaign. Every campaign includes the driver.",
      'p', None, BODY, mt=10, **custom_type('Inter', 400, 15, 1.6)),
    button("Get Campaign Pricing →", "/get-pricing/", mt=20, align="justify"),
    button("Call or Text (469) 279-2511", "tel:+14692792511", 'ghost', mt=10, align="justify"),
], css_classes="mm-quote mm-pquote", padding=box(26), border_border="solid", border_width=box(1),
   border_color="#2EE6F040", border_radius=box(20), _title="Quote card")

links = card([
    small_title("Campaign options"),
    Wd("icon-list", icon_list=[{"_id": nid(), "text": t, "link": {"url": u, "is_external": "", "nofollow": ""},
                                "selected_icon": {"value": "fas fa-chevron-right", "library": "fa-solid"}}
                               for t, u in (("Daily campaigns", "/campaigns/daily/"), ("Weekly campaigns", "/campaigns/weekly/"),
                                            ("Monthly campaigns", "/campaigns/monthly/"), ("Multi-city & agency", "/campaigns/multi-city-agency/"),
                                            ("See our work", "/our-work/"))],
       space_between=px(12), icon_size=px(11), icon_color=CYAN, text_color=BODY, text_color_hover=CYAN, text_indent=px(10),
       **custom_type('Inter', 500, 15, 1.5, pre='icon_typography')),
], _title="Campaign links")

SIDE = con([
    con([toc(hide_tablet="hidden-tablet", hide_mobile="hidden-mobile", _title="Table of contents (desktop)"), quote_card],
        flex_gap=gap(20), css_classes="mm-psticky", _title="Sticky: contents + quote"),
    links,
], flex_gap=gap(20), css_classes="mm-pside", hide_tablet="hidden-tablet", hide_mobile="hidden-mobile", _title="Sidebar")

CSS = """selector .mm-pmain,selector .mm-pside{min-width:0}
selector .mm-pfeat img{width:100%!important;height:440px!important;object-fit:cover;border-radius:20px;border:1px solid rgba(255,255,255,.09);display:block}
selector .mm-psticky{position:sticky;top:104px}
selector .mm-pnav .post-navigation{border-top:0;border-bottom:0;padding:0}
selector .mm-pnav .elementor-post-navigation__link a{display:flex;gap:12px;align-items:center;padding:18px 20px;background:#0F1529;border:1px solid rgba(255,255,255,.09);border-radius:16px}
selector .mm-pnav .elementor-post-navigation{gap:16px}
selector .mm-pnav .elementor-post-navigation__separator-wrapper{display:none}
selector .mm-prose h2{scroll-margin-top:110px}
selector .mm-prose table{width:100%;border-collapse:collapse;margin:8px 0 24px;font-size:15px}
selector .mm-prose th,selector .mm-prose td{border:1px solid rgba(255,255,255,.12);padding:10px 12px;text-align:left;vertical-align:top}
selector .mm-prose th{background:#0F1529;color:#EEF2FB}
selector .mm-pabout-logo img{border-radius:12px}
selector .elementor-toc__list-item-text-wrapper a{text-decoration:none}
@media(max-width:1024px){selector .mm-pfeat img{height:380px!important}}
@media(max-width:767px){selector .mm-pfeat img{height:230px!important}selector .mm-pshare{flex-direction:column;align-items:flex-start}}"""

BODY_SEC = con([
    grid([MAIN, SIDE], "minmax(0,1fr) 340px", "1fr", "1fr", g=56),
], content_width="boxed", _title="Post body", padding=box(56, 20, 100, 20), padding_mobile=box(36, 20, 64, 20),
   background_background="classic", background_color="#06080F", custom_css=CSS)

# ---------- 3. Keep reading ----------
RELATED = con([
    eyebrow("Keep reading"),
    h2("More mobile billboard guides", 36, 760),
    Wd("posts", _skin="cards", posts_post_type="post", posts_per_page=3, posts_exclude=["current_post"],
       cards_columns="3", cards_columns_tablet="2", cards_columns_mobile="1",
       cards_thumbnail_size_size="medium_large", cards_item_ratio={"unit": "px", "size": 0.62, "sizes": []}, cards_show_excerpt="yes",
       cards_excerpt_length=18, cards_meta_data=["date"], cards_read_more_text="Read the article →", cards_show_badge="",
       cards_show_avatar="", css_classes="mm-posts",
       nothing_found_message="More guides are on the way. In the meantime, the FAQ answers the most common questions about mobile billboard trucks.",
       _title="Related articles"),
], content_width="boxed", _title="Keep reading", padding=box(90, 20, 90, 20), padding_mobile=box(64, 20, 64, 20),
   background_background="classic", background_color="#0B1020", border_border="solid", border_width=box(1, 0, 0, 0), border_color=LINE)

# ---------- 4. Call to action ----------
CTA = con([
    eyebrow("Ready to plan your campaign?"),
    h2("Put your brand on a MOD Media truck.", 18, 620),
    H("Daily, weekly and monthly LED billboard truck campaigns across Dallas–Fort Worth, Texas and nationwide.", 'p', 'lede', 'muted',
      _element_width='initial', _element_custom_width=px(620)),
    row([button("Get Campaign Pricing →", "/get-pricing/"), button("Call or Text (469) 279-2511", "tel:+14692792511", 'ghost')],
        g=14, wrap=True, margin=box(28, 0, 0, 0)),
], content_width="boxed", _title="Post call to action", css_classes="mm-quote", padding=box(90, 20, 90, 20), padding_mobile=box(64, 20, 64, 20),
   border_border="solid", border_width=box(1, 0, 0, 0), border_color=LINE)

POST = [HEADER, BODY_SEC, RELATED, CTA]
B.mark(POST)
json.dump(POST, open('post_template.json', 'w'))
print('post template KB', len(json.dumps(POST)) // 1024)

if "--publish" in sys.argv:
    sys.path.insert(0, "/tmp/claude-0/s/531577770503/scratchpad")
    from wp import req
    s, r = req('POST', '/wp/v2/elementor_library/67', {"meta": {"_elementor_data": json.dumps(POST)}})
    print('template 67', s, '' if s < 300 else str(r)[:300])
    print('cache', req('DELETE', '/elementor/v1/cache')[0])
