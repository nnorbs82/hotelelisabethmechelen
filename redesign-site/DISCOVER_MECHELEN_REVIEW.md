# Discover Mechelen - review branch

Branch: `discover-mechelen`. Based on main `164ec00c14f86283b50f9a037f8cda16443564b5`.

Do not merge or deploy this work to main until Norbert explicitly gives his final go-ahead after reviewing the finished guide. Approval to prepare this branch is not approval to launch it.

## Review

Open `redesign-site/attractions.html` or the generated `dist/attractions.html`.
The guide extends the existing Attractions collection, separate from hotel Packages.
Six sections cover museums, landmarks, boat trips/walks, food/drink, families and events.
All nine entries have images. The four attribution-bearing additions have been replaced
with sunny photo-based edits of the tower and city hall, a real CC0 museum collection
photograph and an official Technopolis entrance photograph. Technopolis is clearly named
beside its image as required by its published permission; no separate photo-credit caption
is rendered. The museum card now shows an artwork detail, not an invented courtyard.
Final visual approval is still pending. See `DISCOVER_MECHELEN_IMAGE_REVIEW.md`.

The guide has five pre-rendered pages. The multilingual build now extends this to all
12 public page types (60 URLs), including language links and production hreflang/canonical
metadata. See `MULTILINGUAL_REVIEW.md` for verification and remaining review items. Source preview pages remain noindex.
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

## Image review - 30 November 2026

See `DISCOVER_MECHELEN_IMAGE_REVIEW.md` for asset provenance, generation prompts,
rejected tower drafts and the remaining accuracy limitations.

See `DISCOVER_MECHELEN_SEO_REVIEW.md` for completed work, keyword hypotheses and remaining evidence.

## Practical content completion - 30 November 2026

Added a four-stage overnight plan, four expandable visitor questions, direct jump links and verified access notes in all five languages. The guide remains separate from hotel packages. Planning text and image descriptions are editable in the CMS. Historical Search Console data is unavailable; Norbert explicitly authorized proceeding with the new `.com` property and accepted the redirect work as completed. This does not authorize merging the draft branch.

Verification: the rebuilt 60 language pages passed accessibility and language/booking checks. Guide validation covers all five itineraries/question sets and their fragment links. CMS field coverage matches the five-language planning JSON. Browser review confirmed the aligned desktop itinerary, expanding questions, French language switch and Dutch mobile question-to-package navigation, with no horizontal overflow in the 390px mobile frame.
