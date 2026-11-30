const {chromium}=require('playwright');const B='https://healthy-mediumaquamarine-elk-60.hostingersite.com';
const L=(p,s,o)=>p.locator(s,o).filter({visible:true}).first();
(async()=>{const b=await chromium.launch();const out={};
let p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto(B+'/campaigns/weekly/',{waitUntil:'networkidle'});await p.mouse.move(300,500);for(let i=1;i<8;i++){await p.mouse.move(300+i*2,500+i);}
out.labels=await p.$$eval('.mm-header nav.elementor-nav-menu--main.elementor-nav-menu__container > ul > li > a',a=>a.map(x=>x.textContent.trim()));
out.active=await p.$$eval('.mm-header a.mm-active',a=>a.map(x=>x.textContent.trim()));
const camp=L(p,'.mm-header nav.elementor-nav-menu--main.elementor-nav-menu__container > ul > li > a',{hasText:'Campaigns'});await camp.hover();await p.waitForTimeout(500);
out.campSub=await p.$$eval('.mm-header nav.elementor-nav-menu--main.elementor-nav-menu__container > ul > li:first-child .sub-menu a',a=>a.filter(x=>x.offsetParent).map(x=>x.textContent.trim()));
await p.screenshot({path:'menu_desktop.png',clip:{x:0,y:0,width:1440,height:420}});
const cities=L(p,'.mm-header nav.elementor-nav-menu--main.elementor-nav-menu__container > ul > li > a',{hasText:'Cities'});await cities.hover();await p.waitForTimeout(500);
out.citySub=await p.$$eval('.mm-header nav.elementor-nav-menu--main.elementor-nav-menu__container > ul > li:nth-child(2) .sub-menu a',a=>a.filter(x=>x.offsetParent).map(x=>x.textContent.trim()));
await L(p,'.mm-header .elementor-nav-menu--main .sub-menu a',{hasText:'Austin'}).click();await p.waitForLoadState('networkidle');out.clickAustin=p.url();
await L(p,'.mm-header .elementor-button',{hasText:'Get Pricing'}).click();await p.waitForTimeout(1500);
out.getPricingScroll=await p.evaluate(()=>Math.round(document.getElementById('quote').getBoundingClientRect().top));
await L(p,'.mm-hero .elementor-button',{hasText:'Get Campaign Pricing'}).evaluate(e=>e.click());await p.waitForTimeout(1200);
out.heroPricing=await p.evaluate(()=>Math.round(document.getElementById('quote').getBoundingClientRect().top));
await L(p,'.mm-faq .elementor-tab-title').first().click();await p.waitForTimeout(600);
out.faqOpen=await p.evaluate(()=>getComputedStyle(document.querySelector('.mm-faq .elementor-tab-content')).display);
// Our Work from a subpage goes to homepage gallery
await L(p,'.mm-header nav.elementor-nav-menu--main.elementor-nav-menu__container > ul > li > a',{hasText:'Our Work'}).click();await p.waitForLoadState('networkidle');await p.waitForTimeout(800);
out.ourWork=p.url()+' top='+await p.evaluate(()=>Math.round(document.getElementById('gallery').getBoundingClientRect().top));
await p.close();
// phone
p=await b.newPage({viewport:{width:390,height:844}});await p.goto(B+'/mobile-billboards-houston/',{waitUntil:'networkidle'});
await L(p,'.mm-header .elementor-menu-toggle').click();await p.waitForTimeout(600);
out.mobileTop=await p.$$eval('.mm-header nav.elementor-nav-menu--dropdown > ul > li > a',a=>a.filter(x=>x.offsetParent).map(x=>x.textContent.trim()));
await L(p,'.mm-header nav.elementor-nav-menu--dropdown > ul > li:nth-child(2) .sub-arrow').click();await p.waitForTimeout(600);
out.mobileCities=await p.$$eval('.mm-header nav.elementor-nav-menu--dropdown .sub-menu a',a=>a.filter(x=>x.offsetParent).map(x=>x.textContent.trim()));
await p.screenshot({path:'menu_phone.png'});
await L(p,'.mm-header nav.elementor-nav-menu--dropdown .sub-menu a',{hasText:'Frisco'}).click();await p.waitForLoadState('networkidle');out.mobileClick=p.url();
out.bar=await p.$$eval('.elementor-location-footer .elementor-button',a=>a.filter(x=>x.offsetParent).map(x=>x.textContent.trim()+'='+x.getAttribute('href')));
await L(p,'.elementor-location-footer .elementor-button',{hasText:'Get Pricing'}).last().click();await p.waitForTimeout(1500);
out.barPricing=await p.evaluate(()=>Math.round(document.getElementById('quote').getBoundingClientRect().top));
console.log(JSON.stringify(out,null,1));await b.close()})();
