#!/usr/bin/env python3
"""Render the editable city guide into complete HTML in all five site languages."""
import html
import json
import re
from pathlib import Path
from urllib.parse import urlencode, urlsplit

LANGUAGES = ('en', 'nl', 'fr', 'es', 'de')
CATEGORIES = ('museums', 'landmarks', 'water', 'food', 'family', 'events')
NAMES = ('English', 'Nederlands', 'Français', 'Español', 'Deutsch')


def route(lang):
    return 'attractions.html' if lang == 'en' else f'attractions-{lang}.html'


def safe_url(value):
    parts = urlsplit(value or '')
    return value if parts.scheme in ('https', 'http') and parts.netloc else ''


def planning_href(value):
    """Planning links are local pages or section anchors, never executable URLs."""
    pages = 'index|rooms|facilities|packages|meetings|info|attractions|grouprequest|careers|policies|privacypolicy|termsandconditions'
    if not re.fullmatch(rf'(?:#[a-z][a-z0-9_-]*|(?:{pages})\.html(?:#[a-z][a-z0-9_-]*)?)', value or ''):
        raise ValueError(f'Choose a local page or section for the planning link: {value!r}')
    return value


def build(root):
    source = root / 'redesign-site'
    copy = json.loads((source / 'content/discover-mechelen.json').read_text())
    planning = json.loads((source / 'content/discover-planning.json').read_text())
    for lang in LANGUAGES:
        copy[lang].update(planning[lang])
    items = [json.loads(p.read_text()) for p in sorted((source / 'content/attractions').glob('*.json'))]
    shell = (source / 'templates/discover-shell.html').read_text()
    for item in items:
        if item.get('category') not in CATEGORIES:
            raise ValueError(f'Choose a guide category for {item.get("id")}')
    e = lambda value: html.escape(str(value or ''), quote=True)
    metadata = json.loads((source / 'launch-metadata.json').read_text())
    for lang in LANGUAGES:
        t = copy[lang]
        local = lambda item, key: item.get(f'{key}_{lang}') or item.get(f'{key}_en') or ''
        def card(item):
            title = local(item, 'title')
            paragraphs = local(item, 'description').split('\n\n')
            photo = item.get('imageFile') or ''
            image_alt = local(item, 'imageAlt') or title
            media = f'<div class="discover-card-media"><img src="..{e(photo)}" alt="{e(image_alt)}" width="800" height="600" loading="lazy" decoding="async"></div>' if photo.startswith('/images/') else ''
            more = ''.join(f'<p>{e(p).replace(chr(10), "<br>")}</p>' for p in paragraphs[1:])
            details = f'<details class="discover-details"><summary>{e(t["read"])}</summary>{more}</details>' if more else ''
            tip = local(item, 'visitTip')
            tip = f'<p class="discover-tip"><strong>{e(t["tip"])}</strong> {e(tip)}</p>' if tip else ''
            official = safe_url(item.get('link'))
            link = f'<a class="discover-link" href="{e(official)}" target="_blank" rel="noopener noreferrer">{e(t["official"])}</a>' if official else ''
            directions = ''
            if item.get('address'):
                url = 'https://www.google.com/maps/dir/?' + urlencode({'api':1,'origin':'Hotel Elisabeth, Goswin de Stassartstraat 26, Mechelen','destination':item['address']})
                directions = f'<a class="discover-link secondary" href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(t["directions"])}</a>'
            return f'''<article class="discover-card {'has-image' if media else 'text-card'}" id="{e(item['id'])}">{media}<div class="discover-card-copy"><h3>{e(title)}</h3><p class="discover-card-description">{e(paragraphs[0])}</p><div class="discover-card-extra">{details}{tip}<div class="discover-card-links">{link}{directions}</div></div></div></article>'''
        groups = []
        nav = []
        for index, category in enumerate(CATEGORIES):
            selected = sorted((item for item in items if item['category'] == category), key=lambda x:(x.get('order',999),x['id']))
            if not selected:
                continue
            nav.append(f'<a href="#{category}">{e(t["categories"][index])}</a>')
            groups.append(f'''<section class="discover-section" id="{category}" aria-labelledby="heading-{category}"><div class="discover-section-heading"><h2 id="heading-{category}">{e(t['categories'][index])}</h2><p>{e(t['categoryIntro'][index])}</p></div><div class="discover-grid count-{len(selected)}">{''.join(card(item) for item in selected)}</div></section>''')
        nav.extend([f'<a href="#one-night">{e(t["itineraryNav"])}</a>', f'<a href="#visit-questions">{e(t["faqNav"])}</a>'])
        credits = []
        for item in items:
            credit = item.get('imageCredit')
            if not credit or not item.get('imageFile'): continue
            credits.append(f'<li><strong>{e(local(item, "title"))}</strong>: <a href="{e(safe_url(credit.get("source")))}" target="_blank" rel="noopener noreferrer">{e(credit.get("title"))}</a> · {e(credit.get("author"))} · <a href="{e(safe_url(credit.get("licenseUrl")))}" target="_blank" rel="license noopener noreferrer">{e(credit.get("license"))}</a>.</li>')
        credit_block = f'<div class="container-wide discover-credits"><details><summary>{e(t["photoCredits"])}</summary><p>{e(t["photoChanges"])}</p><ul>{"".join(credits)}</ul></details></div>' if credits else ''
        itinerary = '<section class="discover-itinerary container-wide" id="one-night" aria-labelledby="itinerary-heading"><p class="eyebrow">'+e(t['itineraryLabel'])+'</p><h2 id="itinerary-heading">'+e(t['itineraryTitle'])+'</h2><p class="discover-itinerary-intro">'+e(t['itineraryIntro'])+'</p><div class="discover-itinerary-grid">'
        for step in t['itinerarySteps']:
            itinerary += f'<div><h3>{e(step["title"])}</h3><p>{e(step["body"])}</p><a class="discover-link" href="{e(planning_href(step["href"]))}">{e(step["link"])}</a></div>'
        itinerary += '</div></section>'
        faqs = '<section class="discover-faq container-wide" id="visit-questions" aria-labelledby="faq-heading"><div><p class="eyebrow">'+e(t['faqLabel'])+'</p><h2 id="faq-heading">'+e(t['faqTitle'])+'</h2></div><div class="discover-faq-list">'
        for answer in t['faqs']:
            faqs += f'<details><summary>{e(answer["question"])}</summary><div class="discover-faq-answer"><p>{e(answer["answer"])}</p><a class="discover-link" href="{e(planning_href(answer["href"]))}">{e(answer["link"])}</a></div></details>'
        faqs += '</div></section>'
        main = f'''<main id="main-content" tabindex="-1">
<section class="discover-hero"><img src="../headers/attractions.webp" alt="" width="800" height="600" fetchpriority="high"><div class="container-wide discover-hero-copy"><p class="eyebrow">{e(t['eyebrow'])}</p><h1>{e(t['hero']).replace(chr(10),'<br>')}</h1><p>{e(t['intro'])}</p><a class="btn" href="#discover-guide">{e(t['name'])}</a></div></section>
<section class="discover-intro container-wide" id="discover-guide"><p class="eyebrow">{e(t['name'])}</p><div><h2>{e(t['browse'])}</h2><p>{e(t['browseIntro'])}</p></div></section>
<nav class="discover-jump" aria-label="{e(t['jump'])}"><div class="container-wide">{''.join(nav)}</div></nav>
<div class="container-wide discover-collection">{''.join(groups)}</div>
{itinerary}
{faqs}
<section class="discover-planning"><div class="container-wide discover-planning-inner"><h2>{e(t['plan'])}</h2><div><p>{e(t['planBody'])}</p><a class="discover-link" href="info.html?lang={lang}" data-site-link>{e(t['planLink'])}</a></div></div></section>
<section class="discover-closing"><div class="container-wide"><p class="eyebrow">Hotel Elisabeth · Mechelen</p><h2>{e(t['closing']).replace(chr(10),'<br>')}</h2><p>{e(t['closingBody'])}</p><div class="discover-closing-links"><a class="btn btn-solid" href="rooms.html?lang={lang}" data-site-link>{e(t['rooms'])}</a><a class="btn" href="mailto:info@elisabeth-hotel.be">{e(t['contact'])}</a></div></div></section>
{credit_block}
</main>'''
        page = shell.replace('{{MAIN}}', main)
        page = page.replace('<html lang="en">',f'<html lang="{lang}" data-guide-language="{lang}">')
        page = page.replace('actual-site attractions-page','actual-site attractions-page discover-page')
        page = page.replace('assets/experience-pages.css','assets/discover-mechelen.css')
        page = page.replace('assets/attractions.js','assets/discover-mechelen.js')
        page = re.sub(r'<title>.*?</title>',f'<title>{e(t["seoTitle"])}</title>',page)
        page = re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{e(t["seoDescription"])}">',page)
        alternatives = '\n'.join(f'<link rel="alternate" hreflang="{l}" href="{route(l)}">' for l in LANGUAGES)
        page = page.replace('</head>',alternatives+'\n<link rel="alternate" hreflang="x-default" href="attractions.html">\n</head>')
        # The guide uses regular language links: every translated page works without JS.
        menu = ''.join(f'<a href="{route(l)}?lang={l}" hreflang="{l}" lang="{l}"'+(' aria-current="page"' if l==lang else '')+f'>{label}</a>' for l,label in zip(LANGUAGES,NAMES))
        page = re.sub(r'<div class="lang-menu">.*?</div>',f'<div class="lang-menu">{menu}</div>',page)
        page = page.replace('<span class="lang-current">EN</span>',f'<span class="lang-current">{lang.upper()}</span>')
        page = page.replace('Explore Mechelen',e(t['name'])).replace('Discover Mechelen',e(t['name']))
        # Only the guide link is current, including on translated routes.
        page = re.sub(r'<a ([^>]*data-discover-nav[^>]*)>', lambda m: '<a '+re.sub(r'href="[^"]*"', f'href="{route(lang)}"', m.group(1))+'>', page)
        for key, value in t['shell'].items():
            page = re.sub(r'(<[^>]+data-i18n="'+re.escape(key)+r'"[^>]*>)[^<]*(</[^>]+>)',lambda m:m[1]+e(value)+m[2],page)
        page = re.sub(r'(<a[^>]+data-site-link[^>]+href=")([^"?#]+\.html)(")',lambda m:m[1]+m[2]+'?lang='+lang+m[3],page)
        # Restore x-default after changing navigation paths.
        page = re.sub(r'hreflang="x-default" href="[^"]+"','hreflang="x-default" href="attractions.html"',page)
        (source / route(lang)).write_text(page,encoding='utf-8')
        metadata['pages'][route(lang)]={'title':t['seoTitle'],'description':t['seoDescription']}
    # Keep launch metadata deterministic and synchronized with editable guide copy.
    (source / 'launch-metadata.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n')
    print(f'Rendered Discover Mechelen: {len(items)} places, {len(LANGUAGES)} languages')


if __name__ == '__main__':
    build(Path(__file__).resolve().parents[1])
