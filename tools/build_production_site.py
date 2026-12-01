#!/usr/bin/env python3
"""Assemble the approved Elisabeth redesign as a production-ready static site.

This does not deploy anything and does not modify the live root website. It builds
an isolated output directory (default: dist/) from redesign-site/, preserving the
current public route names and adding launch-only SEO metadata.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'redesign-site'
META = json.loads((SOURCE / 'launch-metadata.json').read_text(encoding='utf-8'))
SITE = META['site']
PAGE_META = META['pages']
LANGUAGES = ('en', 'nl', 'fr', 'es', 'de')
TRANSLATED_META = json.loads((SOURCE / 'seo-translations.json').read_text(encoding='utf-8'))
BASE_ROUTES = [route for route in PAGE_META if not re.search(r'-(nl|fr|es|de)\.html$', route)]
BASE_CSS = (ROOT / 'design-preview-v2.css').read_text(encoding='utf-8')
FONT_IMPORT = re.search(r"@import url\('([^']+)'\);", BASE_CSS)
if not FONT_IMPORT or not FONT_IMPORT[1].startswith('https://fonts.googleapis.com/'):
    raise ValueError('Expected the existing Google Fonts stylesheet in the base design')
FONT_URL = FONT_IMPORT[1]


def language_route(base: str, lang: str) -> str:
    return base if lang == 'en' else base.replace('.html', f'-{lang}.html')


def canonical_url(route: str) -> str:
    return SITE['baseUrl'].rstrip('/') + ('/' if route == 'index.html' else '/' + route)

CANONICAL_MAP = {
    'privacy.html': 'privacypolicy.html',
    'terms.html': 'termsandconditions.html',
}

STAR_RATING_REPLACEMENTS = {
    'A contemporary four-star stay in Mechelen': 'A contemporary stay in Mechelen',
    'Een eigentijds viersterrenverblijf in Mechelen': 'Een eigentijds verblijf in Mechelen',
    'Un séjour quatre étoiles contemporain à Malines': 'Un séjour contemporain à Malines',
    'Una estancia contemporánea de cuatro estrellas en Malinas': 'Una estancia contemporánea en Malinas',
    'Ein zeitgemäßer Vier-Sterne-Aufenthalt in Mechelen': 'Ein zeitgemäßer Aufenthalt in Mechelen',
    'A contemporary four-star hotel in central Mechelen': 'A contemporary hotel in central Mechelen',
    'Een eigentijds viersterrenhotel in centraal Mechelen': 'Een eigentijds hotel in centraal Mechelen',
    'Un hôtel quatre étoiles contemporain au centre de Malines': 'Un hôtel contemporain au centre de Malines',
    'Un hotel contemporáneo de cuatro estrellas en el centro de Malinas': 'Un hotel contemporáneo en el centro de Malinas',
    'Ein zeitgemäßes Vier-Sterne-Hotel im Zentrum von Mechelen': 'Ein zeitgemäßes Hotel im Zentrum von Mechelen',
}


def rewrite_route_refs(text: str) -> str:
    text = text.replace('privacy.html', 'privacypolicy.html')
    text = text.replace('terms.html', 'termsandconditions.html')
    return text


def remove_star_rating_claims(text: str) -> str:
    for old, new in STAR_RATING_REPLACEMENTS.items():
        text = text.replace(old, new)
    return text


def production_schema() -> dict:
    return {
        '@context': 'https://schema.org',
        '@type': 'Hotel',
        'name': SITE['name'],
        'url': SITE['baseUrl'] + '/',
        'telephone': SITE['telephone'],
        'email': SITE['email'],
        'image': SITE['baseUrl'] + '/mainslide/1.webp',
        'address': {
            '@type': 'PostalAddress',
            **SITE['address'],
        },
        'amenityFeature': [
            {'@type': 'LocationFeatureSpecification', 'name': 'Indoor pool', 'value': True},
            {'@type': 'LocationFeatureSpecification', 'name': 'Underground parking', 'value': True},
            {'@type': 'LocationFeatureSpecification', 'name': 'Meeting rooms', 'value': True},
            {'@type': 'LocationFeatureSpecification', 'name': 'Free Wi-Fi', 'value': True},
        ],
    }


def inject_meta(text: str, route: str, base: str, lang: str) -> str:
    meta = (PAGE_META[route] if base == 'attractions.html' or lang == 'en'
            else TRANSLATED_META[base][lang])
    title = html.escape(meta['title'])
    description = html.escape(meta['description'], quote=True)
    canonical = canonical_url(route)
    text = re.sub(r'<link\s+rel="(?:canonical|alternate)"[^>]*>\s*', '', text)
    text = re.sub(r'<html\s+lang="[^"]+"', f'<html lang="{lang}"', text, count=1)
    text = text.replace('<head>', f'<head>\n  <script src="assets/language-routes.js"></script>', 1)
    text = re.sub(r'(<html[^>]*)(>)', rf'\1 data-site-language="{lang}" data-site-page="{base[:-5]}"\2', text, count=1)

    text = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', text, count=1, flags=re.S)
    text = re.sub(
        r'<meta\s+name="description"\s+content="[^"]*"\s*/?>',
        f'<meta name="description" content="{description}">',
        text,
        count=1,
        flags=re.I,
    )
    text = re.sub(
        r'<meta\s+name="robots"\s+content="[^"]*"\s*/?>',
        '<meta name="robots" content="index,follow,max-image-preview:large">',
        text,
        count=1,
        flags=re.I,
    )
    if 'name="robots"' not in text:
        text = text.replace('</title>', '</title>\n  <meta name="robots" content="index,follow,max-image-preview:large">', 1)

    extras = [
        '<link rel="preconnect" href="https://fonts.googleapis.com">',
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        f'<link rel="stylesheet" href="{html.escape(FONT_URL, quote=True)}">',
        f'<link rel="canonical" href="{canonical}">',
        *[f'<link rel="alternate" hreflang="{other}" href="{canonical_url(language_route(base, other))}">' for other in LANGUAGES],
        f'<link rel="alternate" hreflang="x-default" href="{canonical_url(base)}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:site_name" content="{html.escape(SITE["name"], quote=True)}">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{description}">',
        f'<meta property="og:url" content="{canonical}">',
        f'<meta property="og:image" content="{SITE["baseUrl"]}/mainslide/1.webp">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{title}">',
        f'<meta name="twitter:description" content="{description}">',
        f'<meta name="twitter:image" content="{SITE["baseUrl"]}/mainslide/1.webp">',
    ]
    text = text.replace('</head>', '  ' + '\n  '.join(extras) + '\n</head>', 1)

    if base == 'index.html':
        schema = json.dumps(production_schema(), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        text = text.replace('</head>', f'  <script type="application/ld+json">{schema}</script>\n</head>', 1)

    return text


def clean_development_chrome(text: str) -> str:
    text = re.sub(r'\s*<div class="dev-note">.*?</div>\s*', '\n', text, flags=re.S)
    text = text.replace('<span>Development build - production website unchanged.</span>', '')
    return text


def build(target: Path):
    if target == ROOT or target == SOURCE or target in ROOT.parents:
        raise ValueError('Build into an isolated output directory, never the source or repository root')
    if target.exists():
        shutil.rmtree(target)
    target.mkdir(parents=True)

    shutil.copytree(SOURCE / 'assets', target / 'assets')
    shutil.copytree(SOURCE / 'content' / 'generated', target / 'content' / 'generated')
    for folder in ['logo', 'headers', 'mainslide']:
        shutil.copytree(ROOT / folder, target / folder)
    shutil.copytree(ROOT / 'images' / 'elisabeth', target / 'images' / 'elisabeth')
    shutil.copy2(ROOT / 'design-preview-v2.css', target / 'design-preview-v2.css')
    shutil.copy2(ROOT / 'design-preview-v2.js', target / 'design-preview-v2.js')

    for base in BASE_ROUTES:
        for lang in LANGUAGES:
            target_name = language_route(base, lang)
            source_name = (target_name if base == 'attractions.html'
                           else next((key for key, value in CANONICAL_MAP.items() if value == base), base))
            text = (SOURCE / source_name).read_text(encoding='utf-8')
            text = remove_star_rating_claims(clean_development_chrome(rewrite_route_refs(text)))
            for folder in ('images', 'logo', 'headers', 'mainslide'):
                text = text.replace(f'../{folder}/', f'{folder}/')
            text = text.replace('../design-preview-v2.js', 'design-preview-v2.js')
            (target / target_name).write_text(inject_meta(text, target_name, base, lang), encoding='utf-8')

    for path in (target / 'assets').glob('*.js'):
        text = path.read_text(encoding='utf-8')
        for prefix in ['headers', 'mainslide', 'logo', 'images']:
            text = text.replace(f'../{prefix}/', f'{prefix}/')
        text = rewrite_route_refs(text)
        text = remove_star_rating_claims(text)
        path.write_text(text, encoding='utf-8')

    preview_js = target / 'design-preview-v2.js'
    preview_js.write_text(remove_star_rating_claims(preview_js.read_text(encoding='utf-8')), encoding='utf-8')

    css = target / 'assets' / 'site.css'
    # Preserve the approved CSS order while removing two serial @import requests.
    # Fonts are discoverable from HTML; the base design is in the site stylesheet.
    base_css = BASE_CSS.replace(FONT_IMPORT[0], '', 1)
    text = css.read_text(encoding='utf-8').replace(
        "@import url('../../design-preview-v2.css');", base_css, 1)
    css.write_text(text, encoding='utf-8')

    for path in (target / 'content' / 'generated').glob('*.json'):
        text = path.read_text(encoding='utf-8').replace('../images/', 'images/')
        text = remove_star_rating_claims(text)
        path.write_text(text, encoding='utf-8')

    # Render the same local CMS content and translation code used by the client.
    # This is an offline HTML build; no browser, external requests or form submissions.
    subprocess.run(['node', str(ROOT / 'tools/render_languages.cjs'), str(target)], check=True, cwd=ROOT)

    routes = [language_route(base, lang) for base in BASE_ROUTES for lang in LANGUAGES]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for route in routes:
        loc = SITE['baseUrl'].rstrip('/') + ('/' if route == 'index.html' else '/' + route)
        sitemap.append(f'  <url><loc>{html.escape(loc)}</loc></url>')
    sitemap.append('</urlset>')
    (target / 'sitemap.xml').write_text('\n'.join(sitemap) + '\n', encoding='utf-8')
    (target / 'robots.txt').write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE['baseUrl']}/sitemap.xml\n", encoding='utf-8')

    (target / 'release-manifest.json').write_text(json.dumps({
        'site': SITE['name'],
        'baseUrl': SITE['baseUrl'],
        'routes': routes,
        'source': 'redesign-site',
    }, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    print(f'Production site assembled at {target}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('target', nargs='?', default='dist', help='Output directory')
    args = parser.parse_args()
    build((ROOT / args.target).resolve())
