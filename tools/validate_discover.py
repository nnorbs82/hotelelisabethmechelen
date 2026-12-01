#!/usr/bin/env python3
"""Check the guide's static content, language routes, CMS categories and safe links."""
import json
from html.parser import HTMLParser
from pathlib import Path
from build_discover_pages import LANGUAGES, CATEGORIES, route

ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):super().__init__();self.tags=[]
    def handle_starttag(self,tag,attrs):self.tags.append((tag,dict(attrs)))
items=[json.loads(p.read_text()) for p in (ROOT/'redesign-site/content/attractions').glob('*.json')]
planning=json.loads((ROOT/'redesign-site/content/discover-planning.json').read_text())
for item in items:
    assert item['category'] in CATEGORIES
    assert item['link'].startswith('https://'),item['id']
for lang in LANGUAGES:
    name=route(lang);source=(ROOT/'redesign-site'/name).read_text();live=(ROOT/'dist'/name).read_text()
    p=Page();p.feed(live)
    tags=p.tags
    assert f'lang="{lang}" data-guide-language="{lang}"' in live
    assert 'noindex' in source and 'noindex' not in live
    assert len([a for tag,a in tags if tag=='article'])==len(items)
    assert {a['id'] for tag,a in tags if tag=='section' and a.get('id') in CATEGORIES}==set(CATEGORIES)
    alternatives={a['hreflang']:a['href'] for tag,a in tags if tag=='link' and a.get('rel')=='alternate'}
    for other in LANGUAGES:
        assert alternatives[other]=='https://hotelelisabethmechelen.com/'+route(other),(lang,other)
    canonicals=[a['href'] for tag,a in tags if tag=='link' and a.get('rel')=='canonical']
    assert canonicals==['https://hotelelisabethmechelen.com/'+name]
    assert 'id="one-night"' in live and 'discover-photo-credit' not in live
    assert 'id="visit-questions"' in live
    ids=[a['id'] for tag,a in tags if a.get('id')]
    assert len(ids)==len(set(ids)),(lang,'duplicate IDs')
    for tag,a in tags:
        if a.get('href','').startswith('#'):
            assert a['href'][1:] in ids,(lang,'broken section link',a['href'])
    import html
    for step in planning[lang]['itinerarySteps']:
        assert html.escape(step['body'],quote=True) in live,(lang,'missing itinerary text')
    for answer in planning[lang]['faqs']:
        assert html.escape(answer['question'],quote=True) in live,(lang,'missing question')
        assert html.escape(answer['answer'],quote=True) in live,(lang,'missing answer')
    assert len([a for tag,a in tags if tag=='img' and a.get('loading')=='lazy'])==len(items)
    has_credits=any(item.get('imageCredit') and item.get('imageFile') for item in items)
    assert ('class="container-wide discover-credits"' in live)==has_credits
    for item in items:
        if item.get('imageAlt_'+lang):
            assert any(a.get('alt')==item['imageAlt_'+lang] for tag,a in tags if tag=='img'),item['id']
    assert alternatives['x-default']=='https://hotelelisabethmechelen.com/attractions.html'
    for item in items:
        title=item[f'title_{lang}'].replace('&','&amp;').replace('’','’')
        assert title in live,(lang,item['id'])
    assert 'city-track' not in live and 'assets/attractions.js' not in live
    for tag,a in tags:
        if a.get('target')=='_blank':assert 'noopener' in a.get('rel','')
print(f'Discover Mechelen validated: {len(items)} places, six sections, five static languages')
