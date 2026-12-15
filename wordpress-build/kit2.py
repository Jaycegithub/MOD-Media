"""Exact design-system values from the reference CSS (ref.css)."""
import json
from wp import req

def px(n, u='px'): return {"unit": u, "size": n, "sizes": []}
def T(_id, title, fam, w, size, lh, ls=None, tt='none', extra=None):
    t = {"_id": _id, "title": title, "typography_typography": "custom", "typography_font_family": fam,
         "typography_font_weight": str(w), "typography_font_size": size,
         "typography_line_height": px(lh, 'em'), "typography_text_transform": tt,
         "typography_letter_spacing": ls if ls is not None else px(0)}
    if extra: t.update(extra)
    return t
CUST = lambda v: {"unit": "custom", "size": v, "sizes": []}

s, r = req('GET', '/wp/v2/elementor_library/6?context=edit'); ps = r['meta']['_elementor_page_settings']

ps['system_typography'] = [
    T('primary', 'Headings', 'Plus Jakarta Sans', 800, px(54), 1.08, px(-0.025, 'em')),
    T('secondary', 'Subheadings', 'Plus Jakarta Sans', 800, px(21), 1.25, px(-0.01, 'em')),
    T('text', 'Body', 'Inter', 400, px(16), 1.65),
    T('accent', 'Eyebrow', 'Inter', 700, px(12), 1, px(0.16, 'em'), 'uppercase'),
]
ps['custom_typography'] = [
    T('hero_h1', 'Hero H1', 'Plus Jakarta Sans', 800, CUST('clamp(42px,6vw,78px)'), 1.02, px(-0.035, 'em')),
    T('section_h2', 'Section H2', 'Plus Jakarta Sans', 800, CUST('clamp(32px,4.4vw,54px)'), 1.08, px(-0.025, 'em')),
    T('card_h3', 'Card H3', 'Plus Jakarta Sans', 800, px(21), 1.25, px(-0.01, 'em')),
    T('lede', 'Lead Paragraph', 'Inter', 400, px(18), 1.65),
    T('small', 'Small Text', 'Inter', 400, px(14), 1.65),
    T('card_p', 'Card Text', 'Inter', 400, px(15), 1.65),
    T('tag', 'Card Tag', 'Inter', 700, px(11), 1, px(0.16, 'em'), 'uppercase'),
    T('button', 'Button', 'Inter', 700, px(15), 1),
    T('nav', 'Navigation', 'Inter', 500, px(15), 1.65),
]
ps['default_generic_fonts'] = 'system-ui, -apple-system, Segoe UI, Roboto, sans-serif'
ps.setdefault('__globals__', {})['button_hover_background_color'] = 'globals/colors?id=primary'
ps['container_width'] = px(1160)
ps['container_padding'] = {"unit": "px", "top": "0", "right": "20", "bottom": "0", "left": "20", "isLinked": False}
ps['space_between_widgets'] = {"column": "0", "row": "0", "isLinked": True, "unit": "px", "size": 0}
# Reference breakpoints: <=1000px and <=640px
ps['viewport_tablet'] = 1000; ps['viewport_mobile'] = 640
ps['viewport_md'] = 641; ps['viewport_lg'] = 1001
ps['active_breakpoints'] = ['viewport_mobile', 'viewport_tablet']

# Global utility classes for effects Elementor has no control for (pseudo-elements, glows, hover lifts).
ps['custom_css'] = r"""/* ---- MOD Media utility classes (mirror the reference design) ---- */
:root{color-scheme:dark}
h1.elementor-heading-title,h2.elementor-heading-title,h3.elementor-heading-title{text-wrap:balance}
.elementor-widget-heading p.elementor-heading-title{margin:0}
.elementor-kit-6 .elementor-element .elementor-button:focus-visible{outline:3px solid #2EE6F0;outline-offset:3px}
/* eyebrow with glowing dot */
.mm-eyebrow .elementor-heading-title{display:flex;align-items:center;gap:10px}
.mm-eyebrow .elementor-heading-title::before{content:"";flex:none;width:8px;height:8px;border-radius:50%;background:#2EE6F0;box-shadow:0 0 12px #2EE6F0}
/* primary button glow + lift */
.mm-btn .elementor-button{transition:transform .2s ease,box-shadow .2s ease,background .2s ease;box-shadow:0 10px 40px -10px rgba(46,230,240,.7)}
.mm-btn .elementor-button:hover{transform:translateY(-2px);box-shadow:0 14px 50px -10px rgba(46,230,240,.9)}
.mm-ghost .elementor-button{transition:background .2s ease}
/* hero */
.mm-hero::before{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;background:radial-gradient(1200px 500px at 70% 30%,rgba(46,230,240,.16),transparent 60%),radial-gradient(800px 400px at 10% 90%,rgba(255,61,139,.14),transparent 60%),linear-gradient(180deg,rgba(6,8,15,.2) 0%,rgba(6,8,15,.75) 60%,#06080F 100%)}
.mm-hero>.e-con-inner{position:relative;z-index:1}
.mm-hero .mm-glow{color:#2EE6F0;text-shadow:0 0 30px rgba(46,230,240,.55),0 0 80px rgba(46,230,240,.35)}
.mm-ticks .elementor-icon-list-items{row-gap:10px}
.mm-ticks .elementor-icon-list-icon{display:none!important}
.mm-ticks .elementor-icon-list-item{gap:8px}
.mm-ticks .elementor-icon-list-item::before{content:"";flex:none;width:16px;height:16px;border-radius:50%;box-sizing:border-box;background:rgba(46,230,240,.14);border:1px solid rgba(46,230,240,.5);box-shadow:inset 0 0 0 3px #06080F,inset 0 0 0 10px #2EE6F0}
/* header */
.mm-header{backdrop-filter:saturate(160%) blur(14px);-webkit-backdrop-filter:saturate(160%) blur(14px)}
.mm-header .elementor-nav-menu--main .elementor-item{position:relative;transition:color .2s}
.mm-header .elementor-nav-menu--main .elementor-item.mm-active{color:#EEF2FB!important}
.mm-header .elementor-nav-menu--main .elementor-item.mm-active::after{content:""!important;display:block!important;position:absolute!important;left:14px!important;right:14px!important;top:auto!important;bottom:0!important;width:auto!important;height:2px!important;border-radius:2px;background:#2EE6F0!important;box-shadow:0 0 8px #2EE6F0;opacity:1!important;transform:none!important;z-index:2}
/* brand strip marquee */
.mm-strip .swiper-wrapper{transition-timing-function:linear!important}
.mm-strip .swiper-slide{display:grid;place-items:center;height:56px}
.mm-strip .swiper-slide img{max-height:38px!important;width:auto!important;max-width:100%;object-fit:contain;opacity:.7;margin:0 auto}
/* service cards */
.mm-svc{overflow:hidden;transition:transform .3s ease,border-color .3s ease}
.mm-svc:hover{transform:translateY(-6px)}
.mm-svc::after{content:"";position:absolute;right:-40%;bottom:-60%;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,rgba(46,230,240,.16),transparent 70%);opacity:.4;transition:opacity .3s;pointer-events:none}
.mm-svc:hover::after{opacity:1}
/* brand wall glass tiles */
.mm-lt{position:relative;display:grid!important;place-items:center;min-height:130px;border-radius:18px;background:linear-gradient(180deg,rgba(255,255,255,.06),rgba(255,255,255,.015));border:1px solid rgba(255,255,255,.09);box-shadow:inset 0 1px 0 rgba(255,255,255,.06);transition:transform .35s,box-shadow .35s,border-color .35s}
.mm-lt::before{content:"";position:absolute;inset:0;border-radius:inherit;background:radial-gradient(60% 70% at 50% 50%,rgba(46,230,240,.18),transparent 70%);opacity:0;transition:opacity .35s}
.mm-lt:hover{transform:translateY(-4px);border-color:rgba(46,230,240,.55);box-shadow:0 18px 50px -20px rgba(46,230,240,.6)}
.mm-lt:hover::before{opacity:1}
.mm-lt img{position:relative;z-index:1;width:auto!important;height:auto!important;max-width:66%!important;max-height:60px!important;object-fit:contain;opacity:.78;transition:opacity .35s,filter .35s}
.mm-lt.wide img{max-width:74%!important;max-height:38px!important}
.mm-lt.tall img{max-height:74px!important}
.mm-lt:hover img{opacity:1;filter:drop-shadow(0 0 10px rgba(46,230,240,.55))}
/* gallery figures with caption pills */
.mm-gfig{overflow:hidden}
.mm-gfig .elementor-widget-container,.mm-gfig figure,.mm-gfig a{display:block;height:100%;margin:0;position:relative}
.mm-gfig img{width:100%!important;object-fit:cover;display:block;transition:transform .6s ease;cursor:zoom-in}
.mm-gfig:hover img{transform:scale(1.05)}
.mm-gfig .widget-image-caption{position:absolute!important;left:12px;bottom:12px;margin:0!important;font:600 11px/1 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif!important;letter-spacing:.1em!important;text-transform:uppercase!important;padding:8px 10px!important;border-radius:999px;background:rgba(6,8,15,.75)!important;backdrop-filter:blur(6px);color:#EEF2FB!important;text-align:left!important}
/* industry chips */
.mm-inds .elementor-icon-list-items{gap:12px}
.mm-inds .elementor-icon-list-item{margin:0!important;padding:14px 20px!important;border:1px solid rgba(255,255,255,.09);border-radius:999px;background:rgba(255,255,255,.03)}
.mm-inds .elementor-icon-list-item::after{display:none!important}
/* reviews */
.mm-rvsum{background:radial-gradient(420px 260px at 0% 0%,rgba(46,230,240,.28),transparent 60%),radial-gradient(420px 300px at 100% 100%,rgba(255,61,139,.25),transparent 60%),#0F1529!important}
.mm-av{flex:none}
.mm-av .elementor-heading-title{display:grid;place-items:center;width:100%;height:100%}
.mm-avs>.mm-av+.mm-av{margin-left:-10px!important}
.mm-rcard{overflow:hidden;transition:border-color .4s,box-shadow .4s}
.mm-rcard::before{content:"“"!important;display:block!important;position:absolute!important;left:auto!important;right:18px!important;top:-24px!important;width:auto!important;height:auto!important;opacity:1!important;mix-blend-mode:normal!important;background:none!important;border:0!important;box-shadow:none!important;border-radius:0!important;font:800 170px/1 "Plus Jakarta Sans",Inter,system-ui,-apple-system,"Segoe UI",sans-serif;color:rgba(46,230,240,.12);pointer-events:none;z-index:0}
.mm-rv .swiper-button-disabled{opacity:1!important}
.mm-rv .swiper-slide-active .mm-rcard,.mm-rv .swiper-slide-active>.mm-rcard{border-color:rgba(46,230,240,.55)!important;box-shadow:0 20px 60px -24px rgba(46,230,240,.55)}
.mm-who p{margin:0}
.mm-who strong{display:block;font-weight:700;color:#9AA6C2;font-size:14px}
.mm-who span{display:block;font-size:14px;color:#9AA6C2}
.mm-rv .e-n-carousel{padding:4px 2px 74px!important}
.mm-rv .swiper-pagination{position:absolute!important;text-align:left;top:386px!important;bottom:auto!important;left:0!important;right:auto!important;width:auto!important;transform:none!important;display:flex;gap:8px;line-height:0}
.mm-rv .swiper-pagination-bullet{width:8px!important;height:8px!important;border-radius:999px!important;background:#2A3246!important;opacity:1!important;margin:0!important;transition:width .3s,background .3s}
.mm-rv .swiper-pagination-bullet-active{width:26px!important;background:#2EE6F0!important;box-shadow:0 0 10px #2EE6F0}
.mm-rv .elementor-swiper-button{position:absolute!important;top:366px!important;bottom:auto!important;transform:none!important;width:48px!important;height:48px!important;box-sizing:border-box;border-radius:50%!important;display:grid!important;place-items:center;border:1px solid rgba(255,255,255,.09)!important;background:rgba(255,255,255,.04)!important;color:#EEF2FB!important;font-size:18px!important}
.mm-rv .elementor-swiper-button svg{width:18px;height:18px;fill:#EEF2FB}
.mm-rv .elementor-swiper-button:hover{border-color:#2EE6F0!important}
.mm-rv .elementor-swiper-button-prev{left:auto!important;right:58px!important}
.mm-rv .elementor-swiper-button-next{right:0!important;left:auto!important}
/* feature band */
.mm-feat::before{content:"";position:absolute;inset:0;z-index:0;pointer-events:none;background:linear-gradient(90deg,rgba(6,8,15,.96) 0%,rgba(6,8,15,.8) 40%,rgba(6,8,15,.1) 100%)}
.mm-feat>.e-con-inner{position:relative;z-index:1}
/* faq */
.mm-faq .elementor-accordion-item{border:1px solid rgba(255,255,255,.09)!important;border-radius:14px;background:#0B1020;padding:4px 22px;margin-bottom:12px;overflow:hidden}
.mm-faq .elementor-accordion-item:last-of-type{margin-bottom:0}
.mm-faq .elementor-tab-title{padding:18px 0!important;border:0!important;background:none!important}
.mm-faq .elementor-tab-content{padding:0 0 20px!important;border:0!important;background:none!important}
.mm-faq .elementor-tab-content p{max-width:70ch;margin:0}
.mm-faq .elementor-accordion-icon{font-size:13px;line-height:28px}
.mm-faq .elementor-accordion-icon svg{width:13px;height:13px}
/* quote */
.mm-quote{background:radial-gradient(900px 400px at 85% 0%,rgba(46,230,240,.18),transparent 60%),radial-gradient(700px 400px at 0% 100%,rgba(255,61,139,.16),transparent 60%),#0B1020!important}
.mm-qform{margin-bottom:16px!important}
.mm-qform .elementor-form-fields-wrapper{margin-bottom:0!important}
.mm-qform .mm-fh{margin:0;font:800 24px/1.25 "Plus Jakarta Sans",Inter,system-ui,-apple-system,"Segoe UI",sans-serif;letter-spacing:-.01em;color:#EEF2FB}
.mm-qform .elementor-field-group-campaign>.elementor-field-label{display:none}
.mm-qform .elementor-field-group-campaign .elementor-field-subgroup{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;width:100%}
@media(max-width:640px){.mm-qform .elementor-field-group-campaign .elementor-field-subgroup{grid-template-columns:1fr}}
.mm-qform .elementor-field-group-campaign .elementor-field-option{position:relative;margin:0!important;padding:0!important;width:auto!important}
.mm-qform .elementor-field-group-campaign input{position:absolute;opacity:0}
.mm-qform .elementor-field-group-campaign .elementor-field-option label{display:block!important;cursor:pointer;padding:16px!important;border-radius:12px;border:1px solid rgba(255,255,255,.09);background:rgba(255,255,255,.03);font:600 15px/1.65 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif!important;color:#EEF2FB!important;letter-spacing:0!important;text-transform:none!important;transition:border-color .2s,background .2s}
.mm-qform .elementor-field-group-campaign .elementor-field-option label::after{display:block;font-weight:500;color:#9AA6C2;font-size:13px;margin-top:4px;line-height:1.65}
.mm-qform .elementor-field-group-campaign .elementor-field-option:nth-child(1) label::after{content:"Launches, events, activations"}
.mm-qform .elementor-field-group-campaign .elementor-field-option:nth-child(2) label::after{content:"Promotions & seasonal pushes"}
.mm-qform .elementor-field-group-campaign .elementor-field-option:nth-child(3) label::after{content:"Sustained brand awareness"}
.mm-qform .elementor-field-group-campaign .elementor-field-option:nth-child(4) label::after{content:"Texas & nationwide"}
.mm-qform .elementor-field-group-campaign input:checked+label{border-color:#2EE6F0;background:rgba(46,230,240,.14)}
.mm-qform .elementor-field-group-campaign input:focus-visible+label{outline:2px solid #2EE6F0;outline-offset:2px}
.mm-qform .elementor-field-textual,.mm-qform select{padding:14px 16px!important;min-height:0!important;font-weight:500}
.mm-qform .elementor-field-textual{line-height:normal!important}
.mm-qform select.elementor-field-textual{appearance:auto!important;-webkit-appearance:menulist!important}
.mm-qform .select-caret-down-wrapper{display:none!important}
.mm-qform .elementor-field-group>.elementor-field-label{line-height:normal!important}
.mm-qform .elementor-field:focus{border-color:#2EE6F0!important;box-shadow:0 0 0 3px rgba(46,230,240,.14)!important;outline:none}
.mm-qform .e-form__indicators{margin:0 0 22px!important;padding:0!important}
.mm-qform .e-form__indicators__indicator__progress{height:4px;border-radius:4px;background:linear-gradient(90deg,#26304A calc(50% - 4px),transparent calc(50% - 4px),transparent calc(50% + 4px),#26304A calc(50% + 4px))}
.mm-qform .e-form__indicators__indicator__progress__meter{height:4px!important;border-radius:4px;background:#2EE6F0!important;box-shadow:0 0 10px #2EE6F0;font-size:0!important;line-height:0!important;color:transparent!important;padding:0!important;text-indent:-9999px;overflow:hidden}
.mm-qform .e-form__buttons{display:flex!important;justify-content:flex-end!important;flex-wrap:wrap;gap:12px;width:100%!important;flex:0 0 100%!important;max-width:100%!important}
.mm-qform .e-form__buttons__wrapper{flex:none!important;width:auto!important;padding:0!important;margin:0!important}
.mm-qform .e-form__buttons__wrapper:has(.e-form__buttons__wrapper__button-previous){margin-right:auto!important}
.mm-qform .elementor-button{border-radius:999px!important;padding:16px 26px!important;font:700 15px/1 Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif!important;text-transform:none!important;letter-spacing:0!important;min-height:0!important;box-shadow:0 10px 40px -10px rgba(46,230,240,.7)}
.mm-qform .e-form__buttons__wrapper__button-previous{background:rgba(255,255,255,.06)!important;color:#EEF2FB!important;border:1px solid rgba(255,255,255,.09)!important;box-shadow:none!important}
.mm-qform .elementor-message{font-size:16px;color:#C8D1E6}
/* long-form text (blog posts, city intros) */
.mm-prose p,.mm-prose ul,.mm-prose ol{margin:0 0 18px}
.mm-prose h2{font:800 32px/1.15 "Plus Jakarta Sans",Inter,system-ui,sans-serif;letter-spacing:-.02em;color:#EEF2FB;margin:40px 0 14px}
.mm-prose h3{font:800 22px/1.25 "Plus Jakarta Sans",Inter,system-ui,sans-serif;letter-spacing:-.01em;color:#EEF2FB;margin:28px 0 10px}
.mm-prose a{color:#2EE6F0;text-decoration:underline}
.mm-prose li{margin-bottom:6px}
.mm-prose blockquote{margin:24px 0;padding:4px 0 4px 18px;border-left:3px solid #2EE6F0;color:#EEF2FB}
.mm-prose img{border-radius:16px}
/* breadcrumbs */
.elementor .elementor-widget.mm-crumbs{margin-bottom:16px!important}
/* hero photo: whole photo, never cropped */
.mm-hphoto{--mh:560px}
.mm-hphoto img{width:calc(var(--mh) * var(--r,1.333))!important;max-width:100%!important;height:auto!important;max-height:none!important;display:inline-block;vertical-align:top;border-radius:18px;border:1px solid rgba(255,255,255,.14);box-shadow:0 40px 100px -20px rgba(0,0,0,.8)}
.mm-hero-led .mm-htext,.mm-hero-blur .mm-htext,.mm-hero-blur .mm-hphoto,.mm-ledframe{position:relative;z-index:2}
/* campaign pages: LED screen frame */
.elementor .e-con.mm-ledframe{--width:auto;width:fit-content!important;max-width:100%;justify-self:end;margin-top:14px;padding:14px!important;border-radius:22px;background:linear-gradient(145deg,#1b2238,#0b0f1c);border:1px solid rgba(46,230,240,.35);box-shadow:inset 0 0 0 1px #000,0 0 60px rgba(46,230,240,.2),0 40px 90px -30px #000}
.mm-ledframe .mm-hphoto{--mh:540px}.mm-ledframe .mm-hphoto img{border-radius:10px;border:0;box-shadow:none}
.mm-ledframe .mm-hphoto .elementor-widget-container{position:relative;display:inline-block;line-height:0}
.mm-ledframe .mm-hphoto .elementor-widget-container::after{content:"";position:absolute;inset:0;border-radius:10px;pointer-events:none;background:repeating-linear-gradient(0deg,transparent 0 3px,rgba(0,0,0,.14) 3px 4px)}
.mm-ledframe::before{content:"ON AIR";position:absolute;top:-13px;left:24px;z-index:3;font:700 11px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;color:#2EE6F0;background:#06080F radial-gradient(circle at 12px 50%,#FF3D6E 3.5px,transparent 4px) no-repeat;border:1px solid rgba(46,230,240,.4);padding:7px 11px 7px 24px;border-radius:999px;animation:mmOnAir 1.6s ease-in-out infinite}
.mm-ledframe::after{content:"MOD MEDIA · LED SCREEN";position:absolute;bottom:-12px;left:50%;transform:translateX(-50%);z-index:3;white-space:nowrap;font:600 11px/1 Inter,system-ui,sans-serif;letter-spacing:.1em;color:#9AA6C2;background:#06080F;padding:6px 11px;border-radius:999px;border:1px solid rgba(255,255,255,.1)}
@keyframes mmOnAir{50%{box-shadow:0 0 14px rgba(255,61,110,.35)}}
/* city pages: blurred backdrop from the page's own photo */
.mm-hero-blur>.e-con-inner{position:static}
.elementor .mm-hero-blur .elementor-widget.mm-hbg{position:absolute!important;inset:-60px;width:auto!important;max-width:none!important;margin:0!important;z-index:0;pointer-events:none}
.mm-hbg .elementor-widget-container,.mm-hbg img{width:100%!important;height:100%!important}
.mm-hbg img{object-fit:cover;filter:blur(40px) saturate(1.35);opacity:.6;transform:scale(1.1)}
.mm-hbg::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(6,8,15,.96) 0%,rgba(6,8,15,.8) 45%,rgba(6,8,15,.35) 100%)}
.mm-hero-blur .mm-hphoto{text-align:right}
@media(max-width:1000px){.mm-hphoto,.mm-ledframe .mm-hphoto{--mh:500px}.elementor .e-con.mm-ledframe{justify-self:start}.mm-hero-blur .mm-hphoto{text-align:left}.mm-hbg::after{background:linear-gradient(180deg,rgba(6,8,15,.95) 0%,rgba(6,8,15,.85) 55%,rgba(6,8,15,.5) 100%)}}
@media(max-width:640px){.mm-hphoto,.mm-ledframe .mm-hphoto{--mh:420px}.elementor .e-con.mm-ledframe{padding:10px!important}}
.elementor .e-con.mm-ledframe::before,.elementor .e-con.mm-ledframe::after{width:auto!important;height:auto!important;right:auto!important;inset:auto;opacity:1!important;mix-blend-mode:normal!important;display:block}
.elementor .e-con.mm-ledframe::before{top:-13px!important;left:24px!important;bottom:auto!important}
.elementor .e-con.mm-ledframe::after{bottom:-12px!important;left:50%!important;top:auto!important}
/* header dropdown menus */
.mm-header .elementor-nav-menu--main .sub-arrow{margin-left:6px;display:inline-flex;transition:transform .25s ease}
.mm-header .elementor-nav-menu--main .sub-arrow svg{width:12px!important;height:12px!important;fill:currentColor;opacity:.75}
.mm-header .elementor-nav-menu--main a.has-submenu.highlighted .sub-arrow,.mm-header .elementor-nav-menu--main li:hover>a.has-submenu .sub-arrow{transform:rotate(180deg)}
.mm-header .elementor-nav-menu--main a.has-submenu.highlighted{color:#EEF2FB!important}
.mm-header .elementor-nav-menu--main .sub-menu{min-width:280px!important;padding:44px 10px 10px!important;margin-top:6px!important;border:1px solid rgba(46,230,240,.18)!important;border-radius:18px!important;background:linear-gradient(90deg,#2EE6F0,#FF3D8B) top/100% 2px no-repeat,rgba(11,16,32,.97)!important;-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);box-shadow:0 30px 70px -20px rgba(0,0,0,.85),0 0 40px -10px rgba(46,230,240,.18)!important;overflow:hidden;animation:mmDrop .22s cubic-bezier(.2,.8,.2,1)}
.mm-header .elementor-nav-menu--main .sub-menu::before{position:absolute;top:16px;left:24px;font:700 11px/1 Inter,system-ui,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#2EE6F0}
.mm-header .elementor-nav-menu--main li.menu-item-101>.sub-menu::before{content:"Campaign types"}
.mm-header .elementor-nav-menu--main li.menu-item-106>.sub-menu::before{content:"Cities we serve"}
.mm-header .elementor-nav-menu--main li.menu-item-106>.sub-menu{min-width:440px!important;columns:2;column-gap:6px}
.mm-header .elementor-nav-menu--main .sub-menu li{break-inside:avoid}
.mm-header .elementor-nav-menu--main .sub-menu a.elementor-sub-item{position:relative;display:flex!important;align-items:center;gap:10px;border-radius:11px;padding:12px 34px 12px 14px!important;font:500 15px/1.3 Inter,system-ui,sans-serif!important;color:#C8D1E6!important;background:transparent!important;border:0!important;transition:background .2s,color .2s,padding .2s}
.mm-header .elementor-nav-menu--main .sub-menu a.elementor-sub-item::before{content:"";width:6px;height:6px;border-radius:50%;background:rgba(46,230,240,.35);flex:none;transition:background .2s,box-shadow .2s}
.mm-header .elementor-nav-menu--main .sub-menu a.elementor-sub-item::after{content:"→";position:absolute;right:14px;top:50%;transform:translate(-6px,-50%);opacity:0;color:#2EE6F0;transition:opacity .2s,transform .2s}
.mm-header .elementor-nav-menu--main .sub-menu a.elementor-sub-item:hover,.mm-header .elementor-nav-menu--main .sub-menu a.elementor-sub-item:focus-visible,.mm-header .elementor-nav-menu--main .sub-menu a.elementor-sub-item.elementor-item-active{background:rgba(46,230,240,.09)!important;color:#FFFFFF!important}
.mm-header .elementor-nav-menu--main .sub-menu a.elementor-sub-item:hover::before,.mm-header .elementor-nav-menu--main .sub-menu a.elementor-sub-item.elementor-item-active::before{background:#2EE6F0;box-shadow:0 0 10px #2EE6F0}
.mm-header .elementor-nav-menu--main .sub-menu a.elementor-sub-item:hover::after{opacity:1;transform:translate(0,-50%)}
@keyframes mmDrop{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
.mm-header nav.elementor-nav-menu--dropdown .sub-arrow svg{width:14px!important;height:14px!important}
.mm-header nav.elementor-nav-menu--dropdown .sub-menu a.elementor-sub-item{padding-left:34px!important;color:#C8D1E6!important}
/* phone menu */
.mm-header nav.elementor-nav-menu--main li.mm-mcta{display:none!important}
@media(max-width:1000px){
.elementor-menu-toggle.elementor-active+nav.elementor-nav-menu--dropdown{height:calc(100dvh - 75px)!important;max-height:none!important;overflow-y:auto!important;overscroll-behavior:contain}
.mm-header nav.elementor-nav-menu--dropdown{background:#070A14!important;border-top:1px solid rgba(255,255,255,.06);box-shadow:0 40px 80px rgba(0,0,0,.6)}
.mm-header nav.elementor-nav-menu--dropdown>ul{padding:10px 20px 40px!important;background:transparent!important;display:flex!important;flex-direction:column}
.mm-header nav.elementor-nav-menu--dropdown li,.mm-header nav.elementor-nav-menu--dropdown a{background:transparent!important}
.mm-header nav.elementor-nav-menu--dropdown>ul>li:not(.mm-mcta){border-bottom:1px solid rgba(255,255,255,.07)}
.mm-header nav.elementor-nav-menu--dropdown>ul>li>a.elementor-item{display:flex!important;align-items:center;justify-content:space-between;padding:18px 2px!important;font:700 19px/1.2 'Plus Jakarta Sans',Inter,system-ui,sans-serif!important;letter-spacing:-.01em;color:#EEF2FB!important;border:0!important}
.mm-header nav.elementor-nav-menu--dropdown>ul>li>a.elementor-item.elementor-item-active,.mm-header nav.elementor-nav-menu--dropdown>ul>li.current-menu-ancestor>a.elementor-item{color:#2EE6F0!important}
.mm-header nav.elementor-nav-menu--dropdown .sub-arrow{width:34px;height:34px;margin:0!important;padding:0!important;display:inline-grid!important;place-items:center;border-radius:50%;background:rgba(255,255,255,.06);transition:transform .25s ease,background .2s}
.mm-header nav.elementor-nav-menu--dropdown .sub-arrow svg{width:13px!important;height:13px!important;fill:#EEF2FB}
.mm-header nav.elementor-nav-menu--dropdown a.highlighted .sub-arrow{transform:rotate(180deg);background:rgba(46,230,240,.15)}
.mm-header nav.elementor-nav-menu--dropdown .sub-menu{padding:0 0 14px!important;background:transparent!important;border:0!important}
.mm-header nav.elementor-nav-menu--dropdown li.menu-item-106>.sub-menu[style*="block"]{display:grid!important;grid-template-columns:1fr 1fr;column-gap:8px}
.mm-header nav.elementor-nav-menu--dropdown .sub-menu a.elementor-sub-item{display:flex!important;align-items:center;gap:10px;padding:11px 4px!important;font:500 16px/1.3 Inter,system-ui,sans-serif!important;color:#AEB8D0!important;border:0!important;border-radius:10px}
.mm-header nav.elementor-nav-menu--dropdown .sub-menu a.elementor-sub-item::before{content:"";width:6px;height:6px;border-radius:50%;background:rgba(46,230,240,.4);flex:none}
.mm-header nav.elementor-nav-menu--dropdown .sub-menu a.elementor-sub-item:hover,.mm-header nav.elementor-nav-menu--dropdown .sub-menu a.elementor-sub-item.elementor-item-active{color:#FFFFFF!important}
.mm-header nav.elementor-nav-menu--dropdown .sub-menu a.elementor-sub-item.elementor-item-active::before{background:#2EE6F0;box-shadow:0 0 10px #2EE6F0}
.mm-header nav.elementor-nav-menu--dropdown li.mm-mcta{border:0!important}
.mm-header nav.elementor-nav-menu--dropdown li.mm-mcta-primary{margin-top:26px}
.mm-header nav.elementor-nav-menu--dropdown li.mm-mcta>a.elementor-item{justify-content:center!important;margin-top:10px;padding:16px 20px!important;border-radius:999px!important;font:700 16px/1 Inter,system-ui,sans-serif!important}
.mm-header nav.elementor-nav-menu--dropdown li.mm-mcta-primary>a.elementor-item{background:#2EE6F0!important;color:#031317!important;box-shadow:0 0 30px rgba(46,230,240,.35)}
.mm-header nav.elementor-nav-menu--dropdown li.mm-mcta-ghost>a.elementor-item{background:rgba(255,255,255,.06)!important;color:#EEF2FB!important;border:1px solid rgba(255,255,255,.12)!important}
.mm-header .elementor-menu-toggle{border:1px solid rgba(255,255,255,.1);transition:background .2s}
.mm-header .elementor-menu-toggle.elementor-active{background:rgba(46,230,240,.12)!important}
body.mm-menu-open{overflow:hidden}
}
/* end phone menu */
/* gallery: whole photos in a masonry layout */
.elementor .e-con.mm-masonry{display:block!important;columns:3 300px;column-gap:16px}
.mm-masonry>.elementor-widget{break-inside:avoid;margin:0 0 16px!important;width:100%!important}
.mm-wfig figure,.mm-wfig a{display:block;position:relative;margin:0;border-radius:16px;overflow:hidden;border:1px solid rgba(255,255,255,.09)}
.mm-wfig img{width:100%!important;height:auto!important;display:block;transition:transform .6s ease;cursor:zoom-in}
.mm-wfig:hover img{transform:scale(1.03)}
.mm-wfig .widget-image-caption{position:absolute!important;left:12px;bottom:12px;margin:0!important;font:600 11px/1 Inter,system-ui,sans-serif!important;letter-spacing:.1em!important;text-transform:uppercase!important;padding:8px 10px!important;border-radius:999px;background:rgba(6,8,15,.75)!important;backdrop-filter:blur(6px);color:#EEF2FB!important;text-align:left!important}
/* videos: whole frame, rounded, never cropped */
.elementor .mm-video{margin:0!important;max-width:none;width:100%}
.mm-video video{display:block;width:100%;height:auto;aspect-ratio:16/9;background:#0A0F1E;border-radius:20px;border:1px solid rgba(255,255,255,.1);box-shadow:0 40px 90px -30px rgba(0,0,0,.85),0 0 60px -20px rgba(46,230,240,.25)}
.mm-video figcaption{margin-top:14px;text-align:left;font:500 13px/1.5 Inter,system-ui,sans-serif;color:#9AA6C2}
/* legal pages, footer legal links, form note */
.mm-legal h2{font:800 24px/1.3 'Plus Jakarta Sans',Inter,sans-serif;color:#EEF2FB;margin:38px 0 12px;letter-spacing:-.01em}
.mm-legal p,.mm-legal li{color:#C8D1E6}.mm-legal a,.mm-legal-links a,.mm-fnote a{color:#2EE6F0;text-decoration:none}
.mm-legal a:hover,.mm-legal-links a:hover,.mm-fnote a:hover{text-decoration:underline}
.mm-fnote{margin:0;font:400 13px/1.5 Inter,system-ui,sans-serif;color:#9AA6C2}
/* blog cards (Blog page + Keep reading): date on top, no footer line, hover lift */
.mm-posts .elementor-post{height:100%}
.mm-posts .elementor-post__card{background:#0F1529!important;border:1px solid rgba(255,255,255,.09)!important;border-radius:18px!important;overflow:hidden;height:100%;display:flex!important;flex-direction:column;box-shadow:none!important;transition:transform .3s ease,border-color .3s ease,box-shadow .3s ease}
.mm-posts .elementor-post__card:hover{transform:translateY(-6px);border-color:rgba(46,230,240,.45)!important;box-shadow:0 22px 50px rgba(0,0,0,.45),0 0 32px rgba(46,230,240,.12)!important}
.mm-posts .elementor-post__thumbnail__link{order:0;margin-bottom:0!important}
.mm-posts .elementor-post__thumbnail img{transition:transform .6s ease}
.mm-posts .elementor-post__card:hover .elementor-post__thumbnail img{transform:translate(-50%,-50%) scale(1.06)!important}
.mm-posts .elementor-post__meta-data{order:1;border-top:0!important;padding:22px 26px 0!important;margin:0!important;font:600 12px/1.4 Inter,system-ui,sans-serif!important;letter-spacing:.08em;text-transform:uppercase;color:#2EE6F0!important}
.mm-posts .elementor-post__text{order:2;display:flex!important;flex-direction:column;flex-grow:1;padding:10px 26px 26px!important;margin:0!important}
.mm-posts .elementor-post__title{margin:0 0 12px!important}
.mm-posts .elementor-post__title,.mm-posts .elementor-post__title a{font:800 21px/1.3 'Plus Jakarta Sans',Inter,system-ui,sans-serif!important;letter-spacing:-.01em!important;color:#EEF2FB!important;text-decoration:none!important;transition:color .2s}
.mm-posts .elementor-post__card:hover .elementor-post__title a{color:#2EE6F0!important}
.mm-posts .elementor-post__excerpt{margin:0 0 22px!important}
.mm-posts .elementor-post__excerpt p{font:400 15px/1.6 Inter,system-ui,sans-serif!important;color:#9AA6C2!important;margin:0}
.mm-posts .elementor-post__read-more{margin-top:auto;align-self:flex-start;font:700 14px/1 Inter,system-ui,sans-serif!important;letter-spacing:0!important;text-transform:none!important;color:#2EE6F0!important;text-decoration:none!important}
.mm-posts .elementor-post__card:hover .elementor-post__read-more{text-decoration:underline!important;text-underline-offset:4px}
.mm-posts .elementor-post__badge{display:none}
@media (prefers-reduced-motion:reduce){.mm-posts .elementor-post__card,.mm-posts .elementor-post__thumbnail img{transition:none}.mm-posts .elementor-post__card:hover{transform:none}}
.mm-posts .elementor-posts-nothing-found{color:#C8D1E6;font:400 18px/1.6 Inter,system-ui,sans-serif;padding:34px;border:1px dashed rgba(46,230,240,.35);border-radius:18px;background:rgba(46,230,240,.04);max-width:780px}
.mm-empty{max-width:780px;padding:30px 32px;border:1px dashed rgba(46,230,240,.35);border-radius:18px;background:rgba(46,230,240,.04)}
.mm-empty p{margin:0}.mm-empty a{color:#2EE6F0;text-decoration:none}
.e-con:has(.elementor-post) .mm-empty{display:none}
/* footer social icons */
.mm-social .elementor-social-icon{border:1px solid rgba(255,255,255,.12);transition:background .2s,border-color .2s,transform .2s}
.mm-social .elementor-social-icon:hover{background:#2EE6F0!important;border-color:#2EE6F0;transform:translateY(-2px)}
.mm-social .elementor-social-icon:hover i,.mm-social .elementor-social-icon:hover svg{color:#031317!important;fill:#031317!important}
/* accessibility: links inside text are underlined, comparison table row headers */
.elementor-tab-content a,.mm-prose a,.mm-legal a,.mm-empty a,.mm-fnote a,.elementor-widget-text-editor p a{text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}
.mm-table tbody th{font:700 15px/1.6 Inter,system-ui,sans-serif;color:#EEF2FB;width:22%}.mm-table thead td{background:#111830}.mm-table tbody tr:last-child th{border-bottom:0}
/* gallery tiles: photo fills the whole tile (Elementor image CSS loads later when CSS is embedded) */
.elementor .mm-gfig figure,.elementor .mm-gfig a,.elementor .mm-gfig .elementor-widget-container{display:block!important;width:100%!important;height:100%}
.elementor .mm-gfig img{display:block!important;width:100%!important}
/* end hero */
.mm-crumbs .rank-math-breadcrumb p{margin:0;font:500 13px/1.4 Inter,system-ui,sans-serif;color:#9AA6C2}
.mm-crumbs .rank-math-breadcrumb a{color:#9AA6C2;text-decoration:none}
.mm-crumbs .rank-math-breadcrumb a:hover{color:#EEF2FB}
.mm-crumbs .rank-math-breadcrumb .separator{margin:0 8px;color:#2EE6F0}
/* comparison table */
.mm-table{overflow-x:auto}
.mm-table table{width:100%;min-width:620px;border-collapse:separate;border-spacing:0;border:1px solid rgba(255,255,255,.09);border-radius:18px;overflow:hidden;background:#0B1020}
.mm-table th,.mm-table td{padding:16px 18px;text-align:left;vertical-align:top;border-bottom:1px solid rgba(255,255,255,.09);border-left:0;border-right:0;border-top:0;background:none}
.mm-table thead th{font:800 17px/1.3 "Plus Jakarta Sans",Inter,system-ui,sans-serif;color:#EEF2FB;background:#111830}
.mm-table thead th a{color:#2EE6F0;text-decoration:none}
.mm-table tbody td:first-child{font-weight:700;color:#EEF2FB;width:22%}
.mm-table tbody tr:last-child td{border-bottom:0}
/* contact lines */
.mm-cl a{text-decoration:underline}
/* footer */
.mm-foot a:hover,.mm-foot .elementor-icon-list-item a:hover .elementor-icon-list-text{color:#EEF2FB!important}
"""
st, res = req('POST', '/wp/v2/elementor_library/6', {"meta": {"_elementor_page_settings": ps}})
print(st, 'kit saved' if st == 200 else str(res)[:300])
