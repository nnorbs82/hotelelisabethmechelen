'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {JSDOM}=require('jsdom');
const routes=require('../redesign-site/assets/language-routes.js');
const root=path.resolve(__dirname,'..'),dist=path.join(root,'dist'),origin='https://hotelelisabethmechelen.com';
const read=file=>fs.readFileSync(path.join(dist,file),'utf8');
const canonical=(page,lang)=>origin+(page==='index'&&lang==='en'?'/':'/'+routes.route(page,lang));
const sitemap=read('sitemap.xml');
const activeRooms=Object.values(JSON.parse(read('content/generated/rooms.json'))).filter(room=>(room.status||'available')==='available');
let checked=0;
for(const page of routes.pages){
 const titles=new Set(),descriptions=new Set();
 for(const lang of routes.languages){
  const file=routes.route(page,lang),raw=read(file),dom=new JSDOM(raw,{url:origin+'/'+file}),d=dom.window.document;
  assert.equal(d.documentElement.lang,lang,file);
  assert.equal(d.documentElement.dataset.siteLanguage,lang,file);
  assert.equal(d.querySelectorAll('link[rel="canonical"]').length,1,file);
  assert.equal(d.querySelector('link[rel="canonical"]').href,canonical(page,lang),file);
  const alternates=[...d.querySelectorAll('link[rel="alternate"][hreflang]')];
  assert.equal(alternates.length,6,file);
  for(const other of [...routes.languages,'x-default'])assert.equal(alternates.find(a=>a.hreflang===other)?.href,canonical(page,other==='x-default'?'en':other),file+' alternate '+other);
  assert(sitemap.includes('<loc>'+canonical(page,lang)+'</loc>'),file+' sitemap');
  assert(!d.querySelector('meta[name="robots"]').content.includes('noindex'),file);
  assert(d.querySelector('main h1')?.textContent.trim(),file+' static heading');
  assert(d.querySelector('main').textContent.trim().length>350,file+' static body');
  assert(!/temporarily unavailable|Loading rooms|Loading facilities|Loading content/i.test(d.querySelector('main').textContent),file+' contains a loading/error placeholder');
  assert.equal(d.querySelectorAll('.lang-menu a[hreflang]').length,5,file+' crawlable language links');
  assert.equal(d.querySelectorAll('script[src="assets/language-routes.js"]').length,1,file);
  assert.equal(d.querySelectorAll('script[src="assets/design-preview-v2-core.js"]').length,0,file+' duplicate core');
  assert.equal(d.querySelectorAll('script[src*="privacy-consent.js"],script[src*="date-picker.js"]').length,0,file+' build-only enhancement scripts');
  const canonicalTags=[...d.querySelectorAll('a[href]')];
  for(const a of canonicalTags){
   const rawHref=a.getAttribute('href');
   if(rawHref.startsWith('#'))continue;
   const url=new URL(a.href),base=routes.pageOf(url.pathname);
   if(url.origin===origin&&base){
    const other=a.closest('.lang-menu')?a.hreflang:lang;
    assert.equal(url.pathname.split('/').pop(),routes.route(base,other),file+' link '+rawHref);
    assert(!url.searchParams.has('lang'),file+' old query link '+rawHref);
    assert(fs.existsSync(path.join(dist,url.pathname.split('/').pop())),file+' broken link');
   }
   if(url.hostname==='app.mews.com')assert.equal(url.searchParams.get('language'),routes.locales[lang],file+' booking language');
  }
  for(const node of d.querySelectorAll('[src],link[rel="stylesheet"]')){
   const ref=node.getAttribute('src')||node.getAttribute('href');
   if(!ref||/^(?:https?:|data:)/.test(ref))continue;
   assert(fs.existsSync(path.join(dist,ref.split('?')[0])),file+' missing asset '+ref);
  }
  if(page==='rooms'){
   assert.equal(d.querySelectorAll('.room-mobile-card').length,activeRooms.length,file+' rendered room collection');
   for(const room of activeRooms)assert(d.querySelector('main').textContent.includes(room['name_'+lang]),file+' missing translated room '+room.name_en);
  }
  if(page==='index')assert.equal(d.querySelectorAll('#home-room-preview a').length,3,file+' rendered homepage rooms');
  if(page==='attractions')assert.equal(d.querySelectorAll('.discover-card').length,9,file+' rendered guide');
  if(page==='privacypolicy'||page==='termsandconditions')assert(d.querySelector('#legal-content').textContent.length>1000,file+' translated legal body');
  titles.add(d.title);descriptions.add(d.querySelector('meta[name="description"]').content);
  dom.window.close();checked++;
 }
 assert.equal(titles.size,5,page+' localized titles');
 assert.equal(descriptions.size,5,page+' localized descriptions');
}
// Explicit legacy language requests migrate once, retaining campaign, booking and deep-link information.
for(const lang of routes.languages){
 const before=origin+'/rooms.html?lang='+lang+'&utm_source=test&mewsVoucherCode=A%26B#room-suite';
 const after=new URL(routes.legacyTarget(before));
 assert.equal(after.pathname,'/'+routes.route('rooms',lang));assert.equal(after.hash,'#room-suite');
 assert.equal(after.searchParams.get('mewsVoucherCode'),'A&B');assert.equal(after.searchParams.get('utm_source'),'test');
 assert.equal(routes.legacyTarget(after.href),null);
}
assert.equal(routes.legacyTarget(origin+'/rooms-fr.html'),null);
assert.equal(routes.legacyTarget(origin+'/rooms.html?lang=unsupported'),null);
assert.equal(routes.localizedUrl('https://example.com/rooms.html','nl',origin),null);
assert.equal(routes.localizedUrl('rooms-fr.html#room-suite','de',origin+'/index-fr.html').pathname,'/rooms-de.html');
// Both submit buttons on every booking bar must keep all Mews parameters.
let bookings=0;
for(const page of ['index','rooms','facilities'])for(const lang of routes.languages){
 const file=routes.route(page,lang),dom=new JSDOM(read(file),{url:origin+'/'+file,runScripts:'outside-only'}),w=dom.window,d=w.document,opened=[];
 w.matchMedia=q=>({matches:q.includes('prefers-reduced-motion'),addEventListener(){}});w.requestAnimationFrame=()=>0;
 w.open=()=>assert.fail('Booking bars must allow document link listeners before navigation');
 // Stand-in for a document-level linker: this verifies event propagation and
 // that decoration survives the handoff, not Google's actual session stitching.
 d.addEventListener('click',event=>{
  const link=event.target.closest('a[href]');
  if(!link || new URL(link.href).hostname!=='app.mews.com')return;
  assert.equal(event.defaultPrevented,false,'Native navigation is available to the linker');
  assert.equal(link.isConnected,true);assert.equal(link.target,'_blank');
  assert(link.relList.contains('noopener'));assert(link.relList.contains('noreferrer'));
  const decorated=new URL(link.href);decorated.searchParams.set('_gl','test-linker');link.href=decorated.href;
  opened.push(new URL(link.href));event.preventDefault();
 });
 const tracking=[];w.ElisabethAnalytics={trackBookingEngine:source=>tracking.push(source)};
 for(const script of ['assets/language-routes.js','assets/design-preview-v2-core.js','assets/booking-promotions.js'])w.eval(read(script));
 const form=d.querySelector('[data-booking-form]');assert(form,file+' booking bar');
 const start=form.querySelector('[data-booking-arrival]'),end=form.querySelector('[data-booking-departure]');
 start.value='2099-06-10';end.value='2099-06-12';
 form.querySelector('[data-counter="adults"][data-delta="1"]').click();
 form.querySelector('[data-counter="children"][data-delta="1"]').click();
 for(const code of ['','SUMMER & + 20'])for(const selector of ['.booking-submit','[data-promo-search]']){
  const voucher=form.querySelector('[data-promo-code]');voucher.value=code;voucher.dispatchEvent(new w.Event('input',{bubbles:true}));
  const before=opened.length;form.querySelector(selector).click();assert.equal(opened.length,before+1,file+' '+selector);
  const url=opened.at(-1);
  assert.equal(url.searchParams.get('mewsStart'),'2099-06-10');assert.equal(url.searchParams.get('mewsEnd'),'2099-06-12');
  assert.equal(url.searchParams.get('mewsAdultCount'),'3');assert.equal(url.searchParams.get('mewsChildCount'),'1');
  assert.equal(url.searchParams.get('language'),routes.locales[lang]);assert.equal(url.searchParams.get('mewsVoucherCode'),code);
  assert.equal(url.searchParams.get('_gl'),'test-linker');assert.equal(d.querySelectorAll('[data-booking-bar-handoff]').length,0);
  assert(url.searchParams.has('mewsVoucherCode'));assert.equal(tracking.length,opened.length);assert.equal(tracking.at(-1),'booking_bar');bookings++;
 }
 end.value=start.value;const before=opened.length;form.dispatchEvent(new w.Event('submit',{bubbles:true,cancelable:true}));assert.equal(opened.length,before,file+' rejects invalid dates');assert.equal(tracking.length,before);
 dom.window.close();
}
// Consent changes gate outbound events immediately, without exposing booking details.
{
 const dom=new JSDOM('<!doctype html><html lang="nl"><body class="actual-site"><a id="book" href="https://app.mews.com/distributor/6e37d724-4c4d-4df9-9247-49442b7dd19e?mewsVoucherCode=PRIVATE">Book</a></body></html>',{url:origin+'/index-nl.html',runScripts:'outside-only'}),w=dom.window,d=w.document,calls=[];
 w.gtag=(...args)=>calls.push(args);
 w.eval(read('assets/privacy-consent.js'));
 d.dispatchEvent(new w.Event('DOMContentLoaded'));
 const events=()=>calls.filter(args=>args[0]==='event');
 const analyticsScripts=()=>d.querySelectorAll('script[data-elisabeth-analytics]');
 assert.equal(analyticsScripts().length,0,'No Analytics download before consent');
 w.ElisabethAnalytics.trackBookingEngine('booking_bar');assert.equal(events().length,0);
 d.querySelector('[data-privacy-reject]').click();w.ElisabethAnalytics.trackBookingEngine('booking_bar');assert.equal(events().length,0);
 assert.equal(analyticsScripts().length,0,'Rejecting consent does not load Analytics');
 d.querySelector('[data-privacy-accept]').click();w.ElisabethAnalytics.trackBookingEngine('booking_bar');assert.equal(events().length,1);
 assert.equal(analyticsScripts().length,1);
 assert.equal(analyticsScripts()[0].src,'https://www.googletagmanager.com/gtm.js?id=G-7FGWKLZ3GX','Use the active container installation ID');
 assert.equal(calls.filter(args=>args[0]==='config').length,0,'The container initializes its linked GA4 destination');
 assert.deepEqual(JSON.parse(JSON.stringify(events()[0])),['event','booking_engine_open',{booking_source:'booking_bar',page_language:'nl'}]);
 d.querySelector('#book').addEventListener('click',e=>e.preventDefault());d.querySelector('#book').click();assert.equal(events().length,2);
 assert.equal(events()[1][2].booking_source,'booking_link');assert(!JSON.stringify(events()).includes('PRIVATE'));
 const handoff=d.querySelector('#book').cloneNode(true);handoff.dataset.bookingBarHandoff='true';d.body.appendChild(handoff);
 handoff.addEventListener('click',e=>e.preventDefault());
 w.ElisabethAnalytics.trackBookingEngine('booking_bar');handoff.click();
 assert.equal(events().length,3,'A booking-bar handoff must not also count as a booking-link event');
 assert.equal(events()[2][2].booking_source,'booking_bar');handoff.remove();
 d.querySelector('[data-privacy-reject]').click();w.ElisabethAnalytics.trackBookingEngine('booking_bar');assert.equal(events().length,3);
 assert.equal(w['ga-disable-G-3LDR6VB2J2'],true);
 d.querySelector('[data-privacy-accept]').click();
 assert.equal(analyticsScripts().length,1,'Accepting again does not duplicate the container');
 assert.equal(calls.filter(args=>args[0]==='config').length,0,'Do not add a legacy config call on reacceptance');
 assert.equal(w['ga-disable-G-3LDR6VB2J2'],false);
 dom.window.close();
}
console.log(`Validated ${checked} static language pages, legacy URLs, local links and ${bookings} booking submissions without external requests`);
