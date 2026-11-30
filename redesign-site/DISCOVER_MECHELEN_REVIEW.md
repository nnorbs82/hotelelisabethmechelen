# Discover Mechelen - review branch

Branch: `discover-mechelen`. Based on main `164ec00c14f86283b50f9a037f8cda16443564b5`.

Do not merge or deploy this work to main until Norbert explicitly gives his final go-ahead after reviewing the finished guide. Approval to prepare this branch is not approval to launch it.

## Review

Open `redesign-site/attractions.html` or the generated `dist/attractions.html`.
The guide extends the existing Attractions collection, separate from hotel Packages.
Six sections cover museums, landmarks, boat trips/walks, food/drink, families and events.
New entries without approved photography use intentional text cards. Existing approved
attraction imagery is reused. Their images can be added via the same CMS collection.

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
