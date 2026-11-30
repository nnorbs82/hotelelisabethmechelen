/* Build localized HTML using the site's own renderers and local CMS files.
 * jsdom is a build-only DOM library, not a deployed dependency or a browser.
 * Only explicit repository scripts run; remote resources and network are disabled.
 */
'use strict';
const fs = require('node:fs');
const path = require('node:path');
const {JSDOM, VirtualConsole} = require('jsdom');
const routes = require('../redesign-site/assets/language-routes.js');
const output = path.resolve(process.argv[2] || 'dist');
const origin = 'https://hotelelisabethmechelen.com';

async function render(file) {
  const errors = [], tasks = new Map();
  let taskId = 0, pending = 0;
  const console = new VirtualConsole();
  console.on('error', (...values) => errors.push(values.map(String).join(' ')));
  console.on('jsdomError', error => errors.push(error.message));
  const dom = new JSDOM(fs.readFileSync(path.join(output,file),'utf8'), {
    url: origin+'/'+file, runScripts:'outside-only', virtualConsole:console
  });
  const w = dom.window, d = w.document;
  // Let jsdom's initial document lifecycle finish before evaluating our renderers.
  await new Promise(resolve => w.addEventListener('load',resolve,{once:true}));
  w.__ELISABETH_PRERENDER__ = true;
  w.matchMedia = query => ({matches:query.includes('prefers-reduced-motion'),media:query,addEventListener(){},removeEventListener(){}});
  w.requestAnimationFrame = () => 0;
  w.cancelAnimationFrame = () => {};
  w.scrollTo = () => {};
  w.HTMLElement.prototype.scrollIntoView = () => {};
  w.CSS = {escape:value => String(value).replace(/[^\w-]/g,char=>'\\'+char)};
  w.setInterval = () => 0;
  w.clearInterval = () => {};
  w.setTimeout = (callback,delay=0) => {
    const id=++taskId;
    if(delay<=1000)tasks.set(id,callback);
    return id;
  };
  w.clearTimeout = id => tasks.delete(id);
  // The prototype loader is evaluated explicitly below; document.write must not
  // insert a second copy of the core script into the generated HTML.
  d.write = () => {};
  w.fetch = async raw => {
    const url = new URL(raw,w.location.href);
    if(url.origin!==origin || !url.pathname.startsWith('/content/generated/') || url.search) {
      throw new Error('Static build refused non-CMS request: '+url.href);
    }
    const filename=path.resolve(output,'.'+url.pathname);
    if(!filename.startsWith(output+path.sep))throw new Error('CMS path outside output');
    pending++;
    try {
      const text=fs.readFileSync(filename,'utf8');
      return {ok:true,json:async()=>JSON.parse(text),text:async()=>text};
    } finally {pending--;}
  };
  const lang=d.documentElement.dataset.siteLanguage, page=d.documentElement.dataset.sitePage;
  const menu=d.querySelector('.lang-menu');
  menu.innerHTML=routes.languages.map(other=>`<a href="${routes.route(page,other)}" hreflang="${other}" lang="${other}"${lang===other?' aria-current="page"':''}>${routes.names[other]}</a>`).join('');
  // Make the guide available from the mobile menu on every page too.
  const mobile=d.querySelector('.mobile-menu nav');
  if(mobile&&!mobile.querySelector('[data-discover-nav]')) {
    const link=d.createElement('a');link.href='attractions.html';link.dataset.siteLink='';link.dataset.discoverNav='';link.textContent='Discover Mechelen';
    mobile.insertBefore(link,mobile.querySelector('a[href^="info.html"]'));
  }
  const scripts=[...d.querySelectorAll('script[src]')];
  const evaluate = relative => {
    const filename=path.resolve(output,relative);
    if(!filename.startsWith(output+path.sep))throw new Error('Script outside output');
    w.eval(fs.readFileSync(filename,'utf8')+'\n//# sourceURL='+relative);
  };
  for(const script of scripts) {
    const src=script.getAttribute('src');
    if(/^https?:/.test(src))continue;
    if(src==='design-preview-v2.js')evaluate('assets/design-preview-v2-core.js');
    evaluate(src);
  }
  d.dispatchEvent(new w.Event('DOMContentLoaded'));
  for(let round=0;round<60;round++) {
    await new Promise(resolve=>setImmediate(resolve));
    const callbacks=[...tasks.values()];tasks.clear();
    for(const callback of callbacks)if(typeof callback==='function')callback();
    if(round>=4 && !pending && !tasks.size)break;
    if(round===59)throw new Error(file+': static renderer did not settle');
  }
  w.ElisabethSite.syncInternalLinks();
  w.ElisabethSite.applyGuestCopy();
  w.ElisabethLanguages.sync();
  // Consent/date widgets initialize only in the visitor's browser. Keep original
  // scripts, not scripts appended by runtime enhancement loaders during rendering.
  for(const script of d.querySelectorAll('script[src]'))if(!scripts.includes(script))script.remove();
  // Never bake the build date into live date fields or a dynamic disclosure height.
  d.querySelectorAll('input[type="date"]').forEach(input=>{input.removeAttribute('min');input.removeAttribute('value');});
  d.querySelectorAll('[style*="max-height: 0px"]').forEach(node=>node.style.removeProperty('max-height'));
  if(errors.length)throw new Error(file+': '+errors.join('\n'));
  if(!d.querySelector('main h1')?.textContent.trim())throw new Error(file+': missing rendered heading');
  const html=dom.serialize().replace(/[ \t]+$/gm,'');
  dom.window.close();
  fs.writeFileSync(path.join(output,file),html+'\n');
}

(async()=>{
  const files=fs.readdirSync(output).filter(name=>name.endsWith('.html')).sort();
  for(const file of files)await render(file);
  console.log(`Rendered ${files.length} static pages in ${routes.languages.length} languages using local CMS content`);
})().catch(error=>{console.error(error);process.exitCode=1;});
