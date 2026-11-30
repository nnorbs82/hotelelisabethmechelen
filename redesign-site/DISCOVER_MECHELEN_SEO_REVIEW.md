# Discover Mechelen: SEO implementation and remaining evidence

Review date: 30 November 2026. Draft branch only. Nothing in this document authorizes merging or publishing to main.

## What is implemented

- Five complete static guide pages: `/attractions.html` (EN), `/attractions-nl.html`, `/attractions-fr.html`, `/attractions-es.html`, `/attractions-de.html`.
- Their production output has self-referencing canonical URLs, reciprocal `hreflang` (en/nl/fr/es/de plus x-default to English), and sitemap entries. Language links are normal anchors; the selected file determines the guide language rather than browser-language detection.
- Guide content, navigation and footer translations exist in HTML before JavaScript runs. Descriptive titles and descriptions explain the visitor-guide topic, rather than relying on the decorative hero headline.
- The draft source remains noindex. Production output is prepared for indexing after approval; being indexable does not mean Google has indexed or ranked the page. No sitemap submission or indexing request has been made for this draft.
- Nine attraction/activity entries, local WebP images (three generated illustration drafts still awaiting factual approval), directions from the hotel, official visitor links, accessibility/seasonal notes and arrival/parking links.
- An original, flexible one-night itinerary now helps visitors choose what to do. This is a suggested plan, not a package, bundled admission or claim of first-hand experience. It has no invented travel times, prices or availability.
- Shared grid rows align images, titles, descriptions and links without truncating translations or imposing fixed title heights. Mobile cards stack naturally.

## Existing-site language audit

Completed on the draft branch: all 12 public page types now produce five static language versions (60 URLs). English paths are preserved; NL/FR/ES/DE use the guide's existing filename-suffix convention. The build uses the same CMS content and translation renderers as the interactive frontend, so these are readable HTML pages, not empty shells with language metadata.

Every language version has localized titles/descriptions, reciprocal hreflang including x-default, a self-canonical, sitemap inclusion and ordinary language links. Navigation, footer/legal links, deep links and Mews links retain the page language. Explicit legacy `?lang=` requests redirect in the browser to the corresponding static page, preserving other query parameters and hashes. This client redirect is a compatibility feature, not a claim of a server-side 301. Without JavaScript, each static page remains in its own language; the guide and main content are present in the HTML. Saved/browser preferences no longer override a static language URL.

See `MULTILINGUAL_REVIEW.md` for build details, regression checks and editorial limitations. The implementation is ready for review, not approved for launch or a substitute for fluent translation review.

## Helpful content: what still needs owner input

Original wording and photographs alone are not a completed content strategy. The guide should be reviewed by the hotel team for genuinely useful local insight: their recommended walking sequence, tested rainy-day choices, suitable restaurant suggestions, who each outing suits, and accessibility limitations. No staff recommendation, visit or insider experience has been fabricated. Verify translations with fluent reviewers and maintain current official visitor links. Do not imply guaranteed rankings from a word count, added photo or itinerary.

## Keyword hypotheses, not measured priorities

| Candidate search/theme | Possible destination | Current evidence | Missing evidence |
| --- | --- | --- | --- |
| one night in Mechelen / één nacht in Mechelen | Visitor guide itinerary; later a distinct guide if justified | Relevant to an overnight guest; initial search-result sample only | Market/language search volumes, Search Console visibility, intent and conversion evidence |
| overnachten in Mechelen / hotel Mechelen centrum | Homepage / accommodation pages | Tourism accommodation listings and hotel results illustrate booking intent | Same data, plus a localized competitive review |
| weekend in Mechelen / weekendje Mechelen | Guide for activities; existing Packages for offers | Hotel Vé and Hobbit Hotel have weekend offer pages | Establish whether guests want an itinerary or a bookable offer before choosing target page |
| hotel Mechelen met zwembad / parking | Existing facilities and arrival/accommodation content | These correspond to hotel features | Demand by market, existing query performance, competitive fit |
| family / rainy day / seasonal visits | Guide subsections or later distinct guides | Useful visitor needs; no established traffic estimate | Demand and owner-verified advice; current seasonal facts |

The initial search-result sample is not a localized Google rank report, a keyword-volume estimate or an organic-difficulty score. It supports an intent hypothesis only. No 'very high priority' labels are justified by measured demand yet. Google Ads competition is advertiser competition, not organic ranking difficulty. Search Console impressions describe this property's visibility, not total market search volume.

Evidence needed: Search Console Search results exports for the latest 12–16 months (Queries, Pages, Countries, Devices, Dates, with clicks/impressions/CTR/position), including comparable prior periods where available; market/language-specific historical keyword volumes and seasonality from Keyword Planner or a suitable keyword dataset. Separate branded and non-branded queries; inspect BE/NL and French/English markets, then choose topics based on actual evidence. No Search Console or keyword-volume dataset was available to this audit.

## Measurement and further work

Google Analytics still loads only after the existing optional analytics consent. The draft now sends `booking_engine_open` for valid booking-bar submissions and Mews link clicks, with only `booking_source` (booking_bar/booking_link) and `page_language` as custom fields. It does not add dates, guest counts, voucher values or booking URLs to those custom event fields. Rejecting/revoking consent prevents these events. Automated checks cover consent gating and both booking-bar submit buttons with empty/nonempty codes.

This is outbound interest, not a reservation or revenue. GA4 enhanced measurement may independently log outbound clicks; use the named custom event separately rather than summing both. GA4 receipt, key-event configuration, cross-domain attribution and completed-reservation/revenue reporting remain unverified because account-side access/data is not available. No real bookings, group requests or meeting emails were sent in testing.

Start with this useful guide and a small number of distinct follow-up themes selected from evidence, rather than many near-duplicate keyword pages. A standalone one-night page is not implemented yet; the itinerary is currently a section on the guide. Keep commercial hotel offers on the existing Packages page.

The existing canonical host was checked on 30 November 2026: HTTP and the HTTPS www host both resolved to https://hotelelisabethmechelen.com/ with a successful final response. No domain settings were changed. Before an approved launch: complete the content review, validate the language URLs and sitemap on the deployed host, inspect rendering/indexability in Search Console, and establish an analytics baseline. Technical build checks do not establish Core Web Vitals or actual indexing; field performance, local Business Profile consistency, backlinks and ongoing search performance still need separate verification. Do not promise a rank or timeline.

## Sources reviewed

- Google helpful content: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Google multilingual sites: https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites
- Google alternate language versions: https://developers.google.com/search/docs/specialty/international/localized-versions
- Search Console measurements: https://support.google.com/webmasters/answer/9131543?hl=en
- Keyword Planner historical data/forecasts: https://support.google.com/google-ads/answer/3022575?hl=en
- Initial intent sample: https://www.visitmechelen.be/overnachten
- Initial competitor sample: https://www.hotelve.be/nl/arrangementen/weekendje-weg-in-mechelen
- Initial competitor sample: https://hobbithotels.be/en/arrangement/weekend-in-mechelen/

## Recommended completion order

1. **Finish image and local-content approval.** Reject invented landmark architecture. Three illustration drafts still need correction/verification as documented in `DISCOVER_MECHELEN_IMAGE_REVIEW.md`. Add hotel-team recommendations only after the team supplies or verifies them. Keep attractions separate from existing Packages.
2. **Site-wide language foundation implemented; review next.** Inventory all public routes and their CMS data, then generate fully translated static pages, metadata, normal language links, reciprocal hreflang, self-canonicals and sitemap entries. Preserve existing English routes; extend the guide's `-nl`, `-fr`, `-es`, `-de` file convention unless a tested migration offers a clear benefit. Keep each language throughout navigation and the booking journey. Test old `?lang=` links, hashes and current booking parameters. Review EN/NL/FR first, then DE/ES, and publish only complete reviewed language pages.
3. **Validate demand while language work proceeds.** Obtain the property's latest 12–16 months of Search Console performance exports, then compare market-specific keyword demand and search intent. Prioritize BE/NL plus actual guest markets. Choose one best landing page per distinct intent; do not create duplicate one-night/weekend pages simply for keyword variants. No demand figures are established yet.
4. **Finish on-page and local technical checks.** Confirm descriptive unique titles and headings, natural internal links, image dimensions/compression, preferred domain, HTTPS/redirect behavior, crawlable navigation, robots/indexing settings, sitemap and valid factual Hotel/LocalBusiness structured data where appropriate. Check the hotel details against its actual Google Business Profile. Never invent ratings, amenities or availability for schema. Measure performance rather than assuming WebP alone establishes good Core Web Vitals.
5. **Verify measurement.** Audit consent behavior and GA4/Mews account setup. Track booking-engine clicks separately from completed reservations and revenue; validate cross-domain attribution and a permitted test flow. Do not infer completed bookings from outbound clicks.
6. **Review the complete branch and obtain Norbert's final go-ahead.** Check all five languages on mobile/desktop, CMS edits, room/package/meeting content, existing forms and all booking bars including dates, guest counts and empty/nonempty promo codes. Passing builds is necessary but not a substitute for editorial and visual review. Do not merge main before explicit final approval.
7. **Launch and verify.** Only after approval, deploy main, verify live redirects/canonicals/language pages, submit the sitemap and inspect representative pages in Search Console. Record a baseline and review queries, clicks and reservations after launch. Technical setup can be completed; rankings and organic demand require ongoing measurement and are not guaranteed.

Inputs needed from the hotel: Search Console export; GA4/Mews reporting details or existing configuration evidence for measurement; verified local recommendations and translation/image review. The branch's language implementation and source-side booking-interest tracking are now prepared and verified independently of keyword data. Search demand and account-side measurement remain separate evidence requirements.
