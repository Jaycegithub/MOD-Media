"""Blog post template v3 (Theme Builder: single post, template id 67).
Layout (desktop): sticky "On this page" list on the left, the article in the middle, and on the right a sticky
"About this article" card (reading time, date, topic, share, back link) above a dark quote card.
Tablet and phone: one column with a collapsible contents box and share buttons under the article.
"Keep reading" (related posts) hides itself until other posts are published.
Writes post_template.json; publish with: python3 post_template.py --publish (needs the scratchpad wp.py)."""
import json, sys
import build2 as B
from build2 import H, Wd, con, row, grid, eyebrow, h2, button, custom_type, px, CU, box, gap, LINE, nid

LIVE = "https://modmediadfw.com"
CARD, TEXT, MUTED, BODY, CYAN = "#0F1529", "#EEF2FB", "#9AA6C2", "#C8D1E6", "#2EE6F0"
SANS, HEAD = 'Inter', 'Plus Jakarta Sans'

def card(children, **s):
    s.setdefault("padding", box(24)); s.setdefault("padding_mobile", box(22))
    return con(children, background_background="classic", background_color=CARD, border_border="solid",
               border_width=box(1), border_color=LINE, border_radius=box(18), **s)

def dot_label(t, mb=14):
    return H(t, 'div', None, CYAN, mb=mb, css_classes='mm-eyebrow', **custom_type(SANS, 700, 13, 1.3, tt='uppercase', ls=1.2))

def toc(title, side=False, **x):
    s = dict(title=title, html_tag="div", headings_by_tags=["h2"], container=".mm-prose", marker_view="bullets",
             icon={"value": "", "library": ""}, minimize_box="" if side else "yes", no_headings_message="",
             header_text_color=CYAN if side else TEXT, item_text_color_normal=MUTED if side else BODY,
             item_text_color_hover=TEXT if side else CYAN, item_text_color_active=TEXT if side else CYAN, marker_color=CYAN,
             toggle_button_color=CYAN, header_separator_width=px(0 if side else 1),
             **custom_type(SANS, 700, 12 if side else 17, 1.3, pre='header_typography', **({"tt": "uppercase", "ls": 1.4} if side else {})),
             **custom_type(SANS, 500, 14 if side else 15, 1.45, pre='item_typography'))
    if side:
        s.update(background_color="#00000000", border_width=px(0), padding=px(0), header_background_color="#00000000",
                 css_classes="mm-ptoc")
    else:
        s.update(background_color=CARD, border_color=LINE, border_width=px(1), border_radius=px(18), padding=px(22),
                 header_background_color=CARD)
    s.update(x); return Wd("table-of-contents", **s)

# ---------- 1. Header: breadcrumb, title, summary, details ----------
small = custom_type(SANS, 500, 14, 1.4)
crumbs = row([
    H('<a href="/">Home</a>', 'div', None, MUTED, **small), H('/', 'div', None, "#5B6787", **small),
    H('<a href="/blog/">Blog</a>', 'div', None, MUTED, **small), H('/', 'div', None, "#5B6787", **small),
    Wd("post-info", view="inline", icon_list=[{"_id": nid(), "type": "terms", "taxonomy": "category", "link": "",
                                               "selected_icon": {"value": "", "library": ""}}],
       text_color=CYAN, **custom_type(SANS, 600, 14, 1.4, pre='icon_typography')),
], g=10, wrap=True, margin=box(0, 0, 26, 0), css_classes="mm-crumbs")

HEADER = con([
    crumbs,
    Wd("theme-post-title", header_size="h1", title_color=TEXT, align="left",
       __dynamic__={"title": '[elementor-tag id="mmpt003" name="post-title" settings="%7B%7D"]'},
       typography_typography="globals", __globals__={"typography_typography": "globals/typography?id=section_h2"},
       _element_width="initial", _element_custom_width=px(900)),
    Wd("theme-post-excerpt", text_color=BODY, __dynamic__={"excerpt": '[elementor-tag id="mmex003" name="post-excerpt" settings="%7B%7D"]'},
       _margin=box(20, 0, 0, 0), _element_width="initial", _element_custom_width=px(760), **custom_type(SANS, 400, 19, 1.6)),
    Wd("post-info", view="inline", icon_list=[
        {"_id": nid(), "type": "custom", "custom_text": "By MOD Media", "show_icon": "custom", "selected_icon": {"value": "far fa-user", "library": "fa-regular"}},
        {"_id": nid(), "type": "date", "link": "", "show_icon": "custom", "selected_icon": {"value": "far fa-calendar", "library": "fa-regular"}},
        {"_id": nid(), "type": "custom", "custom_text": "Reading time", "show_icon": "custom", "selected_icon": {"value": "far fa-clock", "library": "fa-regular"}}],
       icon_color=CYAN, text_color=MUTED, space_between=px(26), _margin=box(28, 0, 0, 0), css_classes="mm-pmeta mm-readtime",
       **custom_type(SANS, 500, 14, 1.6, pre='icon_typography')),
], content_width="boxed", boxed_width=px(1320), _title="Post header", css_classes="mm-hero",
   padding=box(72, 20, 72, 20), padding_mobile=box(56, 20, 52, 20),
   background_background="classic", background_color="#06080F", overflow="hidden",
   border_border="solid", border_width=box(0, 0, 1, 0), border_color=LINE)

# ---------- 2. Three columns ----------
LEFT = con([
    con([toc("On this page", side=True, _title="On this page")], css_classes="mm-psticky", _title="Sticky contents"),
], css_classes="mm-pleft", hide_tablet="hidden-tablet", hide_mobile="hidden-mobile", _title="Left: contents")

share_mobile = con([
    H("Share this article", 'div', None, TEXT, mb=12, **custom_type(HEAD, 800, 16, 1.3)),
    Wd("share-buttons", share_buttons=[{"_id": nid(), "button": b} for b in ("facebook", "linkedin", "x-twitter", "email")],
       view="icon", skin="flat", shape="circle", columns="0", alignment="left", color_source="custom",
       primary_color="#2EE6F01A", secondary_color=CYAN, button_size=px(0.85), icon_size=px(1.4, 'em'), column_gap=px(8)),
], margin=box(44, 0, 0, 0), padding=box(22, 0, 22, 0), border_border="solid", border_width=box(1, 0, 1, 0), border_color=LINE,
   hide_desktop="hidden-desktop", _title="Share (tablet and phone)")

about = card([
    row([
        Wd("image", image={"id": 58, "url": f"{LIVE}/wp-content/uploads/2026/11/MOD-Media-Logo-Newest.svg", "alt": "MOD Media", "source": "library"},
           image_size="full", css_classes="mm-pabout-logo", _title="MOD Media logo"),
        H('<a href="/about/">More about us →</a>', 'div', None, CYAN, **custom_type(SANS, 700, 14, 1.4)),
    ], g=16, justify="space-between", wrap=True, margin=box(0, 0, 16, 0), padding=box(0, 0, 16, 0),
       border_border="solid", border_width=box(0, 0, 1, 0), border_color=LINE),
    H("MOD Media runs mobile LED billboard truck campaigns from Rockwall, Texas, across Dallas–Fort Worth, Texas and nationwide. "
      "Every campaign includes the truck and a professional driver.", 'p', None, MUTED, **custom_type(SANS, 400, 15, 1.6)),
], margin=box(36, 0, 0, 0), padding=box(26), _title="About MOD Media")

nav = Wd("post-navigation", show_label="yes", prev_label="Previous article", next_label="Next article", show_arrow="yes",
         arrow="fa fa-angle-left", show_title="yes", show_borders="", label_color=MUTED, title_color=TEXT, title_hover_color=CYAN,
         arrow_color=CYAN, _margin=box(28, 0, 0, 0), css_classes="mm-pnav",
         **custom_type(SANS, 600, 13, 1.4, pre='label_typography'), **custom_type(HEAD, 700, 16, 1.4, pre='title_typography'))

MAIN = con([
    Wd("theme-post-featured-image", image_size="large", css_classes="mm-pfeat",
       __dynamic__={"image": '[elementor-tag id="mmfi003" name="post-featured-image" settings="%7B%7D"]'},
       width=px(100, '%'), _title="Featured image"),
    toc("In this article", _margin=box(28, 0, 0, 0), hide_desktop="hidden-desktop", _title="Contents (tablet and phone)"),
    Wd("theme-post-content", text_color=BODY, css_classes="mm-prose", _margin=box(36, 0, 0, 0), **custom_type(SANS, 400, 17, 1.75)),
    share_mobile, about, nav,
], css_classes="mm-pmain", _title="Article")

about_article = card([
    dot_label("About this article"),
    Wd("post-info", view="traditional", icon_list=[
        {"_id": nid(), "type": "custom", "custom_text": "Reading time", "show_icon": "custom", "selected_icon": {"value": "far fa-clock", "library": "fa-regular"}},
        {"_id": nid(), "type": "date", "link": "", "text_prefix": "Published ", "show_icon": "custom", "selected_icon": {"value": "far fa-calendar", "library": "fa-regular"}},
        {"_id": nid(), "type": "terms", "taxonomy": "category", "text_prefix": "Topic: ", "link": "",
         "show_icon": "custom", "selected_icon": {"value": "far fa-folder-open", "library": "fa-regular"}}],
       icon_color=CYAN, text_color=BODY, space_between=px(12), css_classes="mm-readtime mm-pfacts",
       **custom_type(SANS, 500, 14, 1.5, pre='icon_typography')),
    con([], margin=box(20, 0, 20, 0), border_border="solid", border_width=box(1, 0, 0, 0), border_color=LINE, _title="Divider"),
    H("Share this article", 'div', None, TEXT, mb=12, **custom_type(HEAD, 800, 17, 1.3)),
    Wd("share-buttons", share_buttons=[{"_id": nid(), "button": b} for b in ("facebook", "linkedin", "x-twitter", "email")],
       view="icon", skin="flat", shape="circle", columns="0", alignment="left", color_source="custom",
       primary_color="#2EE6F01A", secondary_color=CYAN, button_size=px(0.8), icon_size=px(1.3, 'em'), column_gap=px(8)),
    H('<a href="/blog/">← Back to all articles</a>', 'div', None, CYAN, mt=16, **custom_type(SANS, 600, 14, 1.4)),
], _title="About this article")

quote_card = con([
    dot_label("Free quote", mb=12),
    H("Plan your LED truck campaign", 'div', None, TEXT, **custom_type(HEAD, 800, 21, 1.25)),
    H("Tell us your dates, city and goal, and we'll send pricing for your campaign. Every campaign includes the driver.",
      'p', None, BODY, mt=10, **custom_type(SANS, 400, 15, 1.6)),
    button("Get Campaign Pricing →", "/get-pricing/", mt=20, align="justify"),
    button("Call or Text (469) 279-2511", "tel:+14692792511", 'ghost', mt=10, align="justify"),
], css_classes="mm-quote mm-pquote", padding=box(24), border_border="solid", border_width=box(1),
   border_color="#2EE6F040", border_radius=box(18), _title="Quote card")

RIGHT = con([
    con([about_article, quote_card], flex_gap=gap(18), css_classes="mm-psticky", _title="Sticky cards"),
], css_classes="mm-pside", hide_tablet="hidden-tablet", hide_mobile="hidden-mobile", _title="Right: about + quote")

READTIME = Wd("html", _title="Reading time (counts the words in the article)", html="""<script>
(function(){function rt(){var c=document.querySelector('.mm-prose');if(!c)return;
var n=(c.innerText||c.textContent||'').split(/\\s+/).filter(Boolean).length,m=Math.max(1,Math.round(n/230));
document.querySelectorAll('.mm-readtime .elementor-post-info__item--type-custom').forEach(function(e){if(/Reading time/.test(e.textContent))e.textContent=m+' min read';});}
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',rt):rt();})();
</script>""")

CSS = """selector .mm-pmain,selector .mm-pside,selector .mm-pleft{min-width:0}
selector .mm-psticky{position:sticky;top:116px}
body.admin-bar selector .mm-psticky{top:148px}
selector .mm-pfeat img{width:100%!important;height:auto!important;aspect-ratio:16/9;object-fit:cover;border-radius:18px;border:1px solid rgba(255,255,255,.09);display:block}
selector .mm-ptoc .elementor-toc__header{padding:0 0 14px!important;border:0!important}
selector .mm-ptoc .elementor-toc__body{padding:0!important;max-height:calc(100vh - 220px);overflow:auto;scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.18) transparent}
selector .mm-ptoc .elementor-toc__list-wrapper{margin:0;padding:0;border-left:1px solid rgba(255,255,255,.12)}
selector .mm-ptoc .elementor-toc__list-item{margin:0}
selector .mm-ptoc .elementor-toc__list-item-text-wrapper{padding:7px 0 7px 14px;margin-left:-1px;border-left:2px solid transparent}
selector .mm-ptoc .elementor-toc__list-item-text-wrapper:before{display:none!important}
selector .mm-ptoc .elementor-toc__list-item-text-wrapper:has(.elementor-item-active){border-left-color:#2EE6F0}
selector .mm-ptoc .elementor-toc__list-item-text.elementor-item-active{font-weight:700}
selector .elementor-toc__list-item-text{text-decoration:none!important}
selector .mm-pfacts .elementor-post-info__terms-list-item{color:#2EE6F0}
selector .mm-pnav .elementor-post-navigation{gap:14px}
selector .mm-pnav .elementor-post-navigation__link a{display:flex;gap:12px;align-items:center;padding:16px 18px;background:#0F1529;border:1px solid rgba(255,255,255,.09);border-radius:16px}
selector .mm-pnav .elementor-post-navigation__separator-wrapper{display:none}
selector .mm-prose h2{scroll-margin-top:110px}
selector .mm-prose table{width:100%;border-collapse:collapse;margin:8px 0 24px;font-size:15px}
selector .mm-prose th,selector .mm-prose td{border:1px solid rgba(255,255,255,.12);padding:10px 12px;text-align:left;vertical-align:top}
selector .mm-prose th{background:#0F1529;color:#EEF2FB}
selector .mm-pabout-logo img{width:170px!important;height:auto;display:block}
selector .mm-pnav .post-navigation__prev--title,selector .mm-pnav .post-navigation__next--title{color:#EEF2FB}
selector .mm-pnav a:hover .post-navigation__prev--title,selector .mm-pnav a:hover .post-navigation__next--title{color:#2EE6F0}
selector .mm-pquote .elementor-button{white-space:nowrap;padding-left:12px;padding-right:12px}
selector .mm-pquote .mm-ghost .elementor-button{font-size:14px}"""

BODY_SEC = con([
    grid([LEFT, MAIN, RIGHT], "210px minmax(0,1fr) 300px", "1fr", "1fr", g=48, _title="3 columns"),
    READTIME,
], content_width="boxed", boxed_width=px(1320), _title="Post body", padding=box(56, 20, 100, 20), padding_mobile=box(36, 20, 64, 20),
   background_background="classic", background_color="#06080F", custom_css=CSS)

# ---------- 3. Keep reading (hidden until other posts exist) ----------
RELATED = con([
    eyebrow("Keep reading"),
    h2("More mobile billboard guides", 36, 760),
    Wd("posts", _skin="cards", posts_post_type="post", posts_per_page=4, posts_exclude=["current_post"],
       cards_columns="2", cards_columns_tablet="1", cards_columns_mobile="1",
       cards_thumbnail_size_size="medium_large", cards_item_ratio={"unit": "px", "size": 0.62, "sizes": []}, cards_show_excerpt="yes",
       cards_excerpt_length=18, cards_meta_data=["date"], cards_read_more_text="Read the article →", cards_show_badge="",
       cards_show_avatar="", css_classes="mm-posts", nothing_found_message="", _title="Related articles"),
], content_width="boxed", _title="Keep reading (shows once other posts are published)", css_classes="mm-related",
   padding=box(90, 20, 90, 20), padding_mobile=box(64, 20, 64, 20),
   background_background="classic", background_color="#0B1020", border_border="solid", border_width=box(1, 0, 0, 0), border_color=LINE,
   custom_css="selector:not(:has(.elementor-post)){display:none}\n@media(min-width:768px){selector .elementor-post__card{display:grid!important;grid-template-columns:42% 1fr;grid-template-rows:auto 1fr}selector .elementor-post__thumbnail__link{grid-column:1;grid-row:1 / span 2;height:100%;width:100%!important}selector .elementor-post__thumbnail{padding-bottom:0!important;height:100%;min-height:230px}selector .elementor-post__meta-data{grid-column:2;grid-row:1}selector .elementor-post__text{grid-column:2;grid-row:2}}")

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
