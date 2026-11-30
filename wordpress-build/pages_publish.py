"""Publish pages_built.json. Refuses to overwrite a page edited in Elementor since our last publish."""
import json, os, sys
from wp import req
P = json.load(open('pages_built.json'))
st = json.load(open('pages_state.json')) if os.path.exists('pages_state.json') else {}
def save(): json.dump(st, open('pages_state.json', 'w'), indent=1)
only = sys.argv[1:] or list(P)
for k in ["campaigns"] + [x for x in P if x != "campaigns"]:
    if k not in only: continue
    p = P[k]
    body = {"title": p["title"], "slug": p["slug"], "status": "publish", "template": "elementor_header_footer",
            "meta": {"_elementor_edit_mode": "builder", "_elementor_template_type": "wp-page", "_elementor_data": json.dumps(p["data"]),
                     "_elementor_page_settings": {"hide_title": "yes"}}}
    if p["parent"]: body["parent"] = st[p["parent"]]["id"]
    if k in st:
        s, r = req('GET', f"/wp/v2/pages/{st[k]['id']}?context=edit&_fields=modified_gmt")
        if r.get('modified_gmt') != st[k]['modified']:
            print(f"STOP {k}: edited in WordPress since our last publish. Merge first."); continue
        s, r = req('POST', f"/wp/v2/pages/{st[k]['id']}", body)
    else:
        s, r = req('POST', "/wp/v2/pages", body)
    if s >= 300: print(k, s, str(r)[:300]); continue
    t, d, kw = p["seo"]
    s2, r2 = req('POST', '/rankmath/v1/updateMeta', {"objectID": r["id"], "objectType": "post",
                 "meta": {"rank_math_title": t, "rank_math_description": d, "rank_math_focus_keyword": kw, **({"rank_math_robots": p["robots"]} if p.get("robots") else {})}})
    s3, r3 = req('GET', f"/wp/v2/pages/{r['id']}?context=edit&_fields=modified_gmt,link")
    st[k] = {"id": r["id"], "modified": r3["modified_gmt"], "link": r3["link"]}; save()
    print(k, s, r["id"], r3["link"], 'seo', s2)
print(req('DELETE', '/elementor/v1/cache')[0])
