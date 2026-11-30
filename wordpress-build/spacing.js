const {chromium}=require('playwright');const B='https://healthy-mediumaquamarine-elk-60.hostingersite.com';
const PAGES=['/','/campaigns/','/campaigns/daily/','/campaigns/weekly/','/campaigns/monthly/','/campaigns/multi-city-agency/','/mobile-billboards-dallas/','/mobile-billboards-fort-worth/','/mobile-billboards-arlington/','/mobile-billboards-frisco-plano/','/mobile-billboards-rockwall-rowlett/','/mobile-billboards-houston/','/mobile-billboards-austin/','/mobile-billboards-san-antonio/','/our-work/','/about/','/get-pricing/','/thank-you/','/faq/'];
(async()=>{const b=await chromium.launch();let bad=0;
for(const w of [1440,390]){const p=await b.newPage({viewport:{width:w,height:900}});
for(const u of PAGES){await p.goto(B+u+'?sp=1',{waitUntil:'domcontentloaded'});await p.waitForTimeout(400);
 const r=await p.evaluate(()=>{const secs=[...document.querySelectorAll('[data-elementor-type=wp-page] > .e-con, [data-elementor-type=wp-page] > .elementor-element.e-con')];
  const bgOf=e=>getComputedStyle(e).backgroundColor;const out=[];
  for(let i=0;i<secs.length;i++){const s=secs[i],R=s.getBoundingClientRect();if(R.height<20)continue;
   const kids=[...s.querySelectorAll('.elementor-widget')].map(k=>k.getBoundingClientRect()).filter(k=>k.height>0);if(!kids.length)continue;
   const top=Math.min(...kids.map(k=>k.top))-R.top, bot=R.bottom-Math.max(...kids.map(k=>k.bottom));
   const prev=secs[i-1],next=secs[i+1];
   if(prev&&bgOf(prev)!==bgOf(s)&&top<40)out.push(`top ${Math.round(top)}px: "${(s.querySelector('h2,h1,h3')||{}).textContent?.trim().slice(0,40)}"`);
   if(next&&bgOf(next)!==bgOf(s)&&bot<40)out.push(`bottom ${Math.round(bot)}px: "${(s.querySelector('h2,h1,h3')||{}).textContent?.trim().slice(0,40)}"`);}
  return out});
 if(r.length){bad+=r.length;console.log(w,u,r.join(' | '))}}
await p.close();}console.log('issues',bad);await b.close()})();
