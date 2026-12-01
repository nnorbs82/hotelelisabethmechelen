#!/usr/bin/env python3
"""Check search-facing release output without contacting Google or booking services."""
import json
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
ORIGIN = 'https://hotelelisabethmechelen.com'
UTILITY_PAGES = ('admin-dashboard.html', 'hoteladmin.html', 'careersadmin.html',
                 'careers-test.html', 'test.html', 'design-preview.html', 'design-preview-v2.html')


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags, self.title = [], ''
        self.in_title = False
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        if tag == 'title':
            self.in_title = True

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


manifest = json.loads((DIST / 'release-manifest.json').read_text())
pages = {name: Page(DIST / name) for name in manifest['routes']}
titles, descriptions, canonicals = [], [], []
for name, page in pages.items():
    assert sum(tag == 'h1' for tag, _ in page.tags) == 1, (name, 'main heading count')
    assert page.title.strip(), (name, 'missing title')
    titles.append(page.title.strip())
    metas = [a['content'] for t, a in page.tags if t == 'meta' and a.get('name') == 'description']
    assert len(metas) == 1 and metas[0].strip(), (name, 'description')
    descriptions.extend(metas)
    canonical = [a['href'] for t, a in page.tags if t == 'link' and a.get('rel') == 'canonical']
    assert len(canonical) == 1 and canonical[0].startswith(ORIGIN + '/'), (name, 'canonical')
    canonicals.extend(canonical)
    ids = [a['id'] for _, a in page.tags if a.get('id')]
    assert len(ids) == len(set(ids)), (name, 'duplicate element IDs')
    for tag, a in page.tags:
        if tag == 'img':
            assert 'alt' in a, (name, 'image missing alt', a.get('src'))
        if tag != 'a' or not a.get('href'):
            continue
        url = urlsplit(urljoin(ORIGIN + '/' + name, a['href']))
        if url.netloc != urlsplit(ORIGIN).netloc or not url.fragment:
            continue
        target_name = url.path.rsplit('/', 1)[-1] or 'index.html'
        if target_name not in pages:
            continue
        target_ids = {attrs['id'] for _, attrs in pages[target_name].tags if attrs.get('id')}
        # Room detail URLs open the existing dialog instead of a static element.
        if target_name.startswith('rooms'):
            target_ids.update('room-' + attrs['data-open-room'] for _, attrs in pages[target_name].tags
                              if attrs.get('data-open-room'))
        assert unquote(url.fragment) in target_ids, (name, 'broken fragment', a['href'])

for label, values in [('titles', titles), ('descriptions', descriptions), ('canonicals', canonicals)]:
    assert len(values) == len(set(values)), (label, [v for v, n in Counter(values).items() if n > 1])
sitemap = ET.parse(DIST / 'sitemap.xml')
assert sitemap.getroot().tag == '{http://www.sitemaps.org/schemas/sitemap/0.9}urlset', 'invalid sitemap namespace'
locations = [node.text for node in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
assert len(locations) == len(set(locations)) and set(locations) == set(canonicals), 'sitemap coverage'
for name in UTILITY_PAGES:
    page = Page(ROOT / name)
    assert any(t == 'meta' and a.get('name') == 'robots' and 'noindex' in a.get('content', '')
               for t, a in page.tags), (name, 'utility page can be indexed')
    assert ORIGIN + '/' + name not in locations, (name, 'utility page in sitemap')

print(f'SEO release validated: {len(pages)} unique titles/descriptions/canonicals, '
      f'sitemap coverage, image alternatives, internal anchors and {len(UTILITY_PAGES)} noindex utility pages')
