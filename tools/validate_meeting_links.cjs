'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {JSDOM} = require('jsdom');
const routes = require('../redesign-site/assets/language-routes.js');
const dist = path.resolve(__dirname, '../dist');
const read = file => fs.readFileSync(path.join(dist, file), 'utf8');
const ids = Object.keys(JSON.parse(read('content/generated/meetings.json')));
const selected = d => d.querySelector('[data-meeting-tab][aria-selected="true"]')?.dataset.meetingTab;
const changeHash = (w, hash) => new Promise((resolve, reject) => {
  const onChange = event => {
    if (new URL(event.newURL).hash !== hash) return;
    clearTimeout(deadline);
    w.removeEventListener('hashchange', onChange);
    resolve();
  };
  const deadline = setTimeout(() => {
    w.removeEventListener('hashchange', onChange);
    reject(new Error('Timed out waiting for hashchange: ' + hash));
  }, 2000);
  w.addEventListener('hashchange', onChange);
  w.location.hash = hash;
});

(async () => {
  assert(ids.length >= 2, 'Need both published meeting rooms for the regression');
  for (const lang of routes.languages) {
    const file = routes.route('meetings', lang);
    const dom = new JSDOM(read(file), {
      url: `https://hotelelisabethmechelen.com/${file}?utm_source=test#meeting-${ids[1]}`,
      runScripts: 'outside-only'
    });
    const w = dom.window, d = w.document;
    await new Promise(resolve => w.addEventListener('load', resolve, {once:true}));
    w.requestAnimationFrame = callback => callback();
    w.CSS = {escape: value => String(value)};
    w.ElisabethSite = {getLanguage: () => lang};
    w.fetch = async file => {
      assert(['content/generated/meetings.json', 'content/generated/meetingsPhotos.json'].includes(file), 'Unexpected network request');
      return {ok:true, json:async () => JSON.parse(read(file))};
    };
    w.eval(read('assets/language-routes.js'));
    w.eval(read('assets/meetings.js'));
    d.dispatchEvent(new w.Event('DOMContentLoaded'));
    for (let i=0; i<4; i++) await new Promise(resolve => setImmediate(resolve));
    assert.equal(selected(d), ids[1], file + ' opens requested room');
    assert(d.querySelector('.meeting-story-image.active').src.endsWith('meeting-room-rooftop-1-web.webp'));
    d.querySelector(`[data-meeting-tab="${ids[0]}"]`).click();
    assert.equal(selected(d), ids[0]);
    assert.equal(w.location.hash, '#meeting-' + ids[0]);
    assert.equal(w.location.search, '?utm_source=test');
    assert.equal(d.querySelector('.lang-menu a[hreflang="fr"]').hash, '#meeting-' + ids[0]);
    await changeHash(w, '#meeting-' + ids[1]);
    assert.equal(selected(d), ids[1], file + ' responds to a section URL change');
    await changeHash(w, '#meeting-nonexistent');
    assert.equal(selected(d), ids[1], file + ' ignores unknown room IDs');
    w.close();
  }
  console.log('Validated meeting-room links, selection, language links and query preservation in five languages; no forms or external requests sent');
})().catch(error => {console.error(error);process.exitCode=1;});
