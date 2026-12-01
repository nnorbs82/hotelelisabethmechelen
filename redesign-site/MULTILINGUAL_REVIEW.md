# Multilingual website and SEO review

30 November 2026. Branch: `discover-mechelen`. Do not merge or launch without Norbert's explicit final approval.

## Delivered

- 12 existing public page types × EN/NL/FR/ES/DE = 60 complete static HTML routes.
- English routes remain unchanged. Other versions use `index-nl.html`, `rooms-fr.html`, etc., following the guide's existing convention.
- CMS-driven homepage, room collection, facilities, packages, meeting content, hotel information and legal text are rendered during the build with the same local renderers the browser uses. Interactive galleries, forms, date pickers and room dialogs initialize normally in the browser.
- Localized titles/descriptions, self-canonicals, six reciprocal language alternates and sitemap inclusion for every page. Existing factual Hotel schema is retained on each homepage; no ratings or offers were invented.
- Language picker uses ordinary links. Normal navigation, room/package/meeting hashes, form privacy links and Mews links stay in the selected language. A static page's language takes precedence over saved/browser preferences.
- Legacy `?lang=` links redirect in JavaScript to the corresponding static file while preserving other query parameters and the fragment. No server-side redirect or domain setting has been changed.
- The mobile menu now includes Discover Mechelen on every page.
- Consent-gated `booking_engine_open` custom event for valid booking-bar submissions and Mews link clicks. The custom fields are limited to `booking_source` and `page_language`. Neither voucher codes nor dates/guest counts are added to event data. This is not a completed-booking conversion.

## Build and maintenance

Use Node 24 and Python 3. Run `npm ci --ignore-scripts` once, then `python3 tools/promote_production_site.py`. The command generates files locally; it does not push or deploy. GitHub's production validation and main-branch CMS rebuild workflows now install the pinned build dependency before rendering. The draft branch still has no main-deployment workflow.

`tools/render_languages.cjs` uses jsdom as an offline build-time DOM library. It evaluates only repository scripts and reads local `content/generated/*.json`; remote scripts, analytics, Mews and EmailJS are never contacted by the renderer. No browser is launched. jsdom is not shipped to visitors. Rendering errors fail the build instead of producing partial pages. Build-time dates and appended enhancement scripts are removed from the output.

Existing text and translations remain editable in the current CMS records and language dictionaries. Search titles/descriptions for the translated hotel pages are in `redesign-site/seo-translations.json`; English metadata remains in `launch-metadata.json`; guide metadata remains in its existing content file. Generated root HTML is output, not the place for manual content edits.

## Verification

- Static checks cover all 60 pages: HTML language, populated main content, canonical/alternate reciprocity, localized metadata, sitemap inclusion, local assets and internal-language links.
- Regression checks cover legacy URL conversion with campaign parameters and room hashes, language-specific Mews links, all three booking bars in five languages, both submit buttons and empty/nonempty voucher codes. Invalid date ranges are rejected. All submissions are intercepted locally; no Mews requests occur in the tests.
- Analytics checks cover no choice, rejection, acceptance and revocation, including the absence of voucher values from custom event data.
- Existing accessibility and guide checks passed. Browser review confirmed Dutch desktop navigation, switching to the French room page, opening room details, typing a promotional code, and following an older language link while preserving its campaign parameter and room fragment. The 390px mobile preview confirmed the Dutch menu and guide link, with no horizontal page overflow. Static validation does not establish field Core Web Vitals or indexing.
- Existing HTTP and HTTPS www addresses resolved to the selected HTTPS non-www canonical host on the review date. Live language URLs can only be verified after an approved deployment.

Commands: `node tools/validate_languages.cjs`, `python3 tools/validate_accessibility.py dist`, `python3 tools/validate_discover.py`, `git diff --check`.

## Still needed before launch / measurement

1. Hotel-team review of translated content and local recommendations. Existing commercial copy and legal terms have not been reinterpreted as part of this migration.
2. Visual approval of the replacement museum collection and official Technopolis photographs documented in `DISCOVER_MECHELEN_IMAGE_REVIEW.md`. The approximate generated venue drafts are no longer used; the selected tower and city-hall edits are unchanged.
3. New-domain measurement when reports become available. Norbert confirmed the `.com` property was just added, old `.be` data is unavailable and redirects are completed. Continue without historical data; it is not a launch prerequisite. Future reports can refine priorities. No search volumes or ranking guarantees have been invented.
4. Account-side verification of GA4 event receipt, Mews completed-booking/revenue reporting and cross-domain attribution. Existing GA4 enhanced measurement may also log generic outbound clicks; do not count both as separate bookings.
5. Final branch review and Norbert's explicit approval. Then deploy, inspect representative live URLs in Search Console and submit the new sitemap.

The guide itinerary and visitor questions can now be edited in Pages CMS under “Discover Mechelen - itineraries & questions”, with one group per language. Practical attraction notes remain under “Discover Mechelen”. Both are rendered as static translated content by the existing build.

Earlier account check on 30 November 2026: Google verification cleared, but Analytics displayed an internal error and incomplete property controls. Event receipt, Mews integration and completed-booking reporting have not been verified. This SEO audit did not retry that failed account session. Source-side automated checks do not establish account-side receipt.

Final technical audit, performance payload reductions and public-listing discrepancies are recorded in `DISCOVER_MECHELEN_SEO_REVIEW.md`. All five guide languages fit the mobile review frame without horizontal overflow. New tests cover unique metadata, sitemap/anchor integrity, utility-page noindex and meeting-room deep links.
