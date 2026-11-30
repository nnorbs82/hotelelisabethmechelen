# Discover Mechelen - review branch

Branch: `discover-mechelen`. Based on main `164ec00c14f86283b50f9a037f8cda16443564b5`.

Do not merge or deploy this work to main until Norbert explicitly gives his final go-ahead after reviewing the finished guide. Approval to prepare this branch is not approval to launch it.

## Review

Open `redesign-site/attractions.html` or the generated `dist/attractions.html`.
The guide extends the existing Attractions collection, separate from hotel Packages.
Six sections cover museums, landmarks, boat trips/walks, food/drink, families and events.
All nine entries now have photographs. The four added photographs show the actual
locations and use CC BY-SA 4.0 images with source and license links in an expandable photography section at the bottom.
Photo credits can be updated alongside images in the same CMS collection.

All five current site languages have complete pre-rendered pages, language links and
production hreflang/canonical metadata. Source preview pages remain noindex.
Edit records under `redesign-site/content/attractions`; choose a category, display order,
image, official URL, address and optional translated visitor tip in Pages CMS.
Guide headings and section introductions live in `redesign-site/content/discover-mechelen.json`.
Run `python3 tools/promote_production_site.py` to regenerate the branch's production output.
This command only changes local files; it does not push or deploy.

## Content verification - 30 November 2026

Official visitor information checked on Visit Mechelen:
- https://www.visitmechelen.be/en/boat-trip-inner-dyle
- https://www.visitmechelen.be/en/het-anker-brewery-distillery
- https://www.visitmechelen.be/en/palace-margaret-austria
- https://www.visitmechelen.be/en/large-beguinage
- https://www.visitmechelen.be/en/dyle-towpath
- https://www.visitmechelen.be/en/node/20/museum-hof-van-busleyden
- https://www.visitmechelen.be/en/st-rumbolds-tower
- https://www.visitmechelen.be/en/technopolis
- https://www.visitmechelen.be/en

No estimated walking times or ticket prices have been invented. Route links allow visitors
to check current directions. Seasonal events link to the official current programme.
The new museum/family/landmark entries are editorial suggestions for owner review.

## Added photography - 30 November 2026

The four WebP photographs below are licensed under CC BY-SA 4.0. The source
photographs were resized and converted to WebP; the layout displays a crop.
These derived image assets retain CC BY-SA 4.0. No AI-generated scenes were used.

- `hof-van-busleyden.webp`: Mechelen Hof van Busleyden seen from the eastern entrance 1.jpg, Ymblanter. Source: https://commons.wikimedia.org/wiki/File:Mechelen_Hof_van_Busleyden_seen_from_the_eastern_entrance_1.jpg
- `technopolis.webp`: Technopolis-ingang-roze-kegel.jpg, Technopolis-AF. Source: https://commons.wikimedia.org/wiki/File:Technopolis-ingang-roze-kegel.jpg
- `st-rumbolds-tower.webp`: Mechelen Sint-Romboutstoren and Grote Markt 1-5 seen from the southeast.jpg, Ymblanter. Source: https://commons.wikimedia.org/wiki/File:Mechelen_Sint-Romboutstoren_and_Grote_Markt_1-5_seen_from_the_southeast.jpg
- `mechelen-ijzerenleen.webp`: Mechelen, straatzicht de IJzerenleen IMG 0087 2019-06-23 11.34.jpg, Michielverbeek. Source: https://commons.wikimedia.org/wiki/File:Mechelen%2C_straatzicht_de_IJzerenleen_IMG_0087_2019-06-23_11.34.jpg

License: https://creativecommons.org/licenses/by-sa/4.0/

See `DISCOVER_MECHELEN_SEO_REVIEW.md` for completed work, keyword hypotheses and remaining evidence.
