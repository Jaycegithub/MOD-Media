const {chromium}=require('playwright');const document_ok=a=>false;
const B='https://healthy-mediumaquamarine-elk-60.hostingersite.com';
const PAGES=['/','/campaigns/','/campaigns/daily/','/campaigns/weekly/','/campaigns/monthly/','/campaigns/multi-city-agency/','/mobile-billboards-dallas/','/mobile-billboards-fort-worth/','/mobile-billboards-arlington/','/mobile-billboards-frisco-plano/','/mobile-billboards-rockwall-rowlett/','/mobile-billboards-houston/','/mobile-billboards-austin/','/mobile-billboards-san-antonio/','/our-work/','/about/','/get-pricing/','/thank-you/','/faq/','/blog/','/privacy-policy/','/terms/'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900}});
const ids={},links=new Map(),problems=[],errs=[];p.on('pageerror',e=>errs.push(p.url()+' '+e.message));
for(const u of PAGES){const r=await p.goto(B+u+'?lc=1',{waitUntil:'networkidle'});if(r.status()!==200)problems.push(u+' status '+r.status());
 const d=await p.evaluate(()=>({ids:[...document.querySelectorAll('[id]')].map(e=>e.id),
   a:[...document.querySelectorAll('a:not(.elementor-accordion-title)')].filter(a=>!a.closest('.elementor-tab-title')).map(a=>({h:a.getAttribute('href'),t:(a.innerText||a.getAttribute('aria-label')||'').trim().slice(0,40)})),
   btn:[...document.querySelectorAll('.elementor-button')].filter(x=>x.tagName==='A'&&!x.getAttribute('href')).length,
   quote:!!document.getElementById('quote'),form:!!document.querySelector('#quote form'),h1:document.querySelectorAll('h1').length}));
 ids[u]=new Set(d.ids);if((!d.quote||!d.form)&&!['/thank-you/','/privacy-policy/','/terms/'].includes(u))problems.push(u+' missing quote form');if(d.h1!==1)problems.push(u+' h1 count '+d.h1);if(d.btn)problems.push(u+' buttons without link '+d.btn);
 for(const a of d.a){if(a.h===null||a.h===''||a.h==='#'){if(!document_ok(a))problems.push(u+' empty link "'+a.t+'" href='+a.h);continue}
  const k=a.h;if(!links.has(k))links.set(k,{from:u,t:a.t});}}
const checked={};
for(const [h,{from,t}] of links){
 if(/^tel:\+14692792511$|^sms:\+14692792511$|^mailto:info@modmediaads\.com$/i.test(h)){continue}
 if(/^(tel|sms|mailto):/.test(h)){problems.push('odd contact link '+h+' on '+from);continue}
 let url;try{url=new URL(h,B+from)}catch(e){problems.push('bad href '+h);continue}
 if(url.host!==new URL(B).host){checked[h]='external';continue}
 const path=url.pathname, hash=url.hash.slice(1);
 if(!checked[path]){const r=await p.request.get(B+path,{maxRedirects:0});checked[path]=r.status();}
 if(checked[path]!==200)problems.push(`${h} -> ${checked[path]} (from ${from}, "${t}")`);
 if(hash){const tgt=h.startsWith('#')?from:path; if(ids[tgt]&&!ids[tgt].has(hash))problems.push(`anchor #${hash} missing on ${tgt} (link "${t}" from ${from})`); if(!ids[tgt])problems.push('anchor target not crawled '+h)}}
console.log('pages',PAGES.length,'unique links',links.size);console.log('external:',Object.keys(checked).filter(k=>checked[k]==='external').join(' | '));
console.log(problems.length?'PROBLEMS:\n'+problems.join('\n'):'NO PROBLEMS');console.log('JS errors:',errs.length?errs:'none');await b.close()})();
