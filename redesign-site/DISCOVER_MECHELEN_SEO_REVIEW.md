# Discover Mechelen: SEO implementation and remaining evidence

Review date: 30 November 2026. Draft branch only. Nothing in this document authorizes merging or publishing to main.

## What is implemented

- Five complete static guide pages: `/attractions.html` (EN), `/attractions-nl.html`, `/attractions-fr.html`, `/attractions-es.html`, `/attractions-de.html`.
- Their production output has self-referencing canonical URLs, reciprocal `hreflang` (en/nl/fr/es/de plus x-default to English), and sitemap entries. Language links are normal anchors; the selected file determines the guide language rather than browser-language detection.
- Guide content, navigation and footer translations exist in HTML before JavaScript runs. Descriptive titles and descriptions explain the visitor-guide topic, rather than relying on the decorative hero headline.
- The draft source remains noindex. Production output is prepared for indexing after approval; being indexable does not mean Google has indexed or ranked the page. No sitemap submission or indexing request has been made for this draft.
- Nine attraction/activity entries, local WebP images (the two generated venue drafts have been replaced with real photographs), directions from the hotel, official visitor links, accessibility/seasonal notes and arrival/parking links.
- An original, flexible four-stage one-night itinerary now covers arrival, afternoon, evening and the following morning. Four practical questions cover rain, children, access limitations and what is included in a hotel booking. This is a suggested plan, not a package, bundled admission or claim of first-hand experience. It has no invented travel times, prices or availability.
- Shared grid rows align images, titles, descriptions and links without truncating translations or imposing fixed title heights. Mobile cards stack naturally.

## Existing-site language audit

Completed on the draft branch: all 12 public page types now produce five static language versions (60 URLs). English paths are preserved; NL/FR/ES/DE use the guide's existing filename-suffix convention. The build uses the same CMS content and translation renderers as the interactive frontend, so these are readable HTML pages, not empty shells with language metadata.

Every language version has localized titles/descriptions, reciprocal hreflang including x-default, a self-canonical, sitemap inclusion and ordinary language links. Navigation, footer/legal links, deep links and Mews links retain the page language. Explicit legacy `?lang=` requests redirect in the browser to the corresponding static page, preserving other query parameters and hashes. This client redirect is a compatibility feature, not a claim of a server-side 301. Without JavaScript, each static page remains in its own language; the guide and main content are present in the HTML. Saved/browser preferences no longer override a static language URL.

See `MULTILINGUAL_REVIEW.md` for build details, regression checks and editorial limitations. The implementation is ready for review, not approved for launch or a substitute for fluent translation review.

## Helpful content: what still needs owner input

Original wording and photographs alone are not a completed content strategy. The guide should be reviewed by the hotel team for genuinely useful local insight: their recommended walking sequence, tested rainy-day choices, suitable restaurant suggestions, who each outing suits, and accessibility limitations. No staff recommendation, visit or insider experience has been fabricated. Verify translations with fluent reviewers and maintain current official visitor links. Do not imply guaranteed rankings from a word count, added photo or itinerary.

## Search Console decision - 30 November 2026

Norbert confirmed that the old primary domain was `elisabeth-hotel.be`, the redirect is already completed, and its historical Search Console data is unavailable. The `hotelelisabethmechelen.com` property has just been added and has no report data yet. Proceed with the new domain. Do not request the unavailable old export again or treat it as a launch prerequisite. Redirect setup is accepted as completed per the owner; this task does not reopen or change it.

Use the new property for future measurement once reports populate. Early days of data are a starting point, not a reliable seasonal or ranking baseline. Build an initial four-week view when enough data exists, then compare equivalent periods and extend the baseline over time. Old-domain history is not assumed to appear in the new property. No monitoring automation has been scheduled.

## Keyword hypotheses, not measured priorities

| Candidate search/theme | Possible destination | Current evidence | Missing evidence |
| --- | --- | --- | --- |
| one night in Mechelen / één nacht in Mechelen | Visitor guide itinerary; later a distinct guide if justified | Relevant to an overnight guest; initial search-result sample only | Market/language search volumes, Search Console visibility, intent and conversion evidence |
| overnachten in Mechelen / hotel Mechelen centrum | Homepage / accommodation pages | Tourism accommodation listings and hotel results illustrate booking intent | Same data, plus a localized competitive review |
| weekend in Mechelen / weekendje Mechelen | Guide for activities; existing Packages for offers | Hotel Vé and Hobbit Hotel have weekend offer pages | Establish whether guests want an itinerary or a bookable offer before choosing target page |
| hotel Mechelen met zwembad / parking | Existing facilities and arrival/accommodation content | These correspond to hotel features | Demand by market, existing query performance, competitive fit |
| family / rainy day / seasonal visits | Guide subsections or later distinct guides | Useful visitor needs; no established traffic estimate | Demand and owner-verified advice; current seasonal facts |

The initial search-result sample is not a localized Google rank report, a keyword-volume estimate or an organic-difficulty score. It supports an intent hypothesis only. No 'very high priority' labels are justified by measured demand yet. Google Ads competition is advertiser competition, not organic ranking difficulty. Search Console impressions describe this property's visibility, not total market search volume.

Proceed using the distinct visitor intents above and the hotel’s verified facilities, with no claimed search volumes or difficulty scores. Future Search Console exports from the new property can refine priorities as data accumulates. Historical old-domain data is unavailable and is not required to complete the draft. Market-specific keyword volumes would be supplementary evidence, not a reason to manufacture traffic estimates.

## Measurement and further work

Google Analytics still loads only after the existing optional analytics consent. The draft now sends `booking_engine_open` for valid booking-bar submissions and Mews link clicks, with only `booking_source` (booking_bar/booking_link) and `page_language` as custom fields. It does not add dates, guest counts, voucher values or booking URLs to those custom event fields. Rejecting/revoking consent prevents these events. Automated checks cover consent gating and both booking-bar submit buttons with empty/nonempty codes.

This is outbound interest, not a reservation or revenue. GA4 enhanced measurement may independently log outbound clicks; use the named custom event separately rather than summing both. GA4 receipt, key-event configuration, cross-domain attribution and completed-reservation/revenue reporting remain unverified. No real bookings, group requests or meeting emails were sent in testing.

### Analytics account audit - 1 December 2026

- Accessed the Hotel Elisabeth property `523621238` in account `304086340`; web stream `13574781985` reports measurement ID `G-3LDR6VB2J2`. The website uses that destination ID. The stream and container diagnostics reported no data in the last 48 hours; Realtime showed zero users before the source fix.
- Google has upgraded the linked Google tag to container `G-7FGWKLZ3GX`. Its existing Analytics destination points to `G-3LDR6VB2J2`. Google's manual installation instructions now specify `https://www.googletagmanager.com/gtm.js?id=G-7FGWKLZ3GX` with the `js` initialization command. The existing website loader `https://www.googletagmanager.com/gtag/js?id=G-3LDR6VB2J2` returned HTTP 404; the instructed container URL returned HTTP 200 and references the correct destination.
- Updated the consent-gated loader in this branch to that installation snippet. The container initializes its existing Analytics destination; removed the separate legacy `config` call, which otherwise added a second script for the retired destination URL. Local browser inspection confirmed that the final preview loads only the instructed container script. The destination ID is retained for consent revocation. No account tags or settings were edited during that initial source fix; the subsequent account-side draft is recorded below.
- Regression checks cover no Analytics download before acceptance or after initial rejection, one container download after acceptance, no duplicate initialization after reacceptance, and immediate suppression of booking-interest events after revocation. Existing checks still cover 60 localized pages and 60 booking submissions.
- End-to-end receipt is **not verified**. During the follow-up report check, Google Analytics returned "Missing permissions" and "You do not have access to the account or property"; closing the dialog/settings did not restore report access. Tag Assistant also failed to connect to the live site and local preview. Do not equate a successful script load or automated checks with events appearing in GA4.
- Cross-domain settings had **no conditions specified**. Mews documents including both the hotel's domain and `mews.com`; configure and verify the link parameter on the actual booking flow once access is available. Booking-bar submissions use `window.open`, so automatic link decoration must be explicitly tested rather than assumed.
- Opened the public Mews booking engine, accepted only performance cookies for the test, and inspected the outer page and booking iframe. No Google script was visible; this does not prove that the private engine settings are blank. The Mews **Google tag manager ID** field and its ecommerce setup still need inspection. Mews's current setup guide expects a `GTM-` container ID; do not paste the website's `G-` ID into that field without verifying compatibility.
- Required continuation: restore GA4 report access, inspect the existing Mews engine's Google tag manager ID, confirm receipt of page views and `booking_engine_open`, then validate Mews ecommerce events, reservation value/currency/transaction IDs and cross-domain attribution through an authorized test flow. Do not create a real reservation or report a booking click as a purchase.

#### Follow-up after administrator sign-in - 1 December 2026

- Norbert confirmed that the Mews **Google tag manager ID** field is blank, that he is the account administrator, and that he signed in again. Analytics Realtime still returned "Missing permissions" in a fresh Analytics tab, followed by an incomplete Admin page. No user permissions were changed; do not request an unnecessary role escalation.
- The hotel Tag Manager account was accessible. In existing account `6336010929`, container `241756186`, added the installation alias **`GTM-WR8FN4FG`** through **Admin > Container Settings > Add ID > Create GTM container ID**. The saved ID is visible alongside `G-7FGWKLZ3GX` and `GT-NGWXV2QK`. This is the same container and existing Analytics destination, not a new Analytics property. Creating the alias is saved immediately; it has not been entered in Mews by the assistant.
- Saved six **unpublished** changes in workspace `2` (Default Workspace): the `Event` and `Page Hostname` built-in variables; `Mews - Performance consent` (Data Layer Variable version 2, key `trackingConsents.performance`, variable `9`); `Mews - Ecommerce events with consent` (trigger `10`); `Mews - GA4 ecommerce` (tag `11`); and cross-domain settings (setting `12`). Overview visibly confirmed **0 Modified, 6 Added, 0 Deleted**. No container version was published.
- The custom-event trigger matches `^(view_item_list|view_item|select_promotion|add_to_cart|remove_from_cart|begin_checkout|add_payment_info|purchase)$` and requires both `Mews - Performance consent` equals `true` and `Page Hostname` equals `app.mews.com`. Mews resets data-layer values for each event, so the consent variable is read on that event rather than inferred from an earlier event.
- The native **Google Analytics: GA4 Event** tag uses measurement ID `G-3LDR6VB2J2` (UI confirmed the Hotel Elisabeth destination), event name `{{Event}}`, **Send Ecommerce data** enabled, source **Data Layer**, and only the consent-gated Mews trigger. No guest-email/user-provided-data mapping, custom HTML or advertising tag was added. This is a draft configuration, not proof of consent handling or revenue receipt in production.
- Cross-domain draft conditions use **Matches RegEx** with `(^|\.)hotelelisabethmechelen\.com$` and `(^|\.)mews\.com$`. Both the existing Analytics destination and the new Mews event tag are listed as affected. Actual linker behavior, including the website's programmatic booking-bar navigation, remains unverified.
- Norbert was asked to enter **`GTM-WR8FN4FG`** in the empty Mews field and save. The following connection check supersedes that pending handoff. Before publishing the six new tracking changes, verify acceptance/rejection behavior, representative ecommerce events and duplicate-pageview behavior; separately verify GA4 receipt and an authorized completed-booking test when report access works. Do not create a paid or real reservation without authorization. The website branch remains separate from main.

#### Mews connection saved and checked - 1 December 2026

- Norbert confirmed **Saved**. After reloading the public Hotel Elisabeth engine at `https://app.mews.com/distributor/6e37d724-4c4d-4df9-9247-49442b7dd19e`, DOM inspection found the outer-page script `https://www.googletagmanager.com/gtm.js?id=GTM-WR8FN4FG`. The booking interface loaded normally. This confirms the configured container is requested by the correct engine; it does not establish event delivery.
- Started Preview from the existing Tag Manager workspace and connected it to that engine. Tag Assistant visibly reported **Connected mews.com**, **1 Google tag found**, and **GTM-WR8FN4FG**. It then displayed **GTM-WR8FN4FG has not been published** and **You do not have access to this container. Contact an administrator for the account to request access.** Continuing the connection dialog did not resolve that message. The connected preview therefore exposed no usable event/tag-firing details. No attempt was made to bypass this access failure or change permissions.
- The Tag Manager workspace remains accessible with **six unpublished changes**. No container version was published, no website source was changed, and no booking or payment was submitted. Do not ask Norbert to repeat the now-completed Mews ID entry or administrator sign-in solely because preview access failed.
- At that stage, remaining measurement checks included preview access, consent acceptance/rejection, actual ecommerce event/tag firing, duplicate page views, GA4 receipt, and cross-domain linker behavior. The subsequent saved-version test below resolves preview access and verifies representative outgoing events. The confirmed script connection alone is not a completed analytics installation or evidence of improved search ranking.

#### Unpublished version saved and preview tested - 1 December 2026

- Norbert supplied a screenshot reproducing the preview error in his browser and confirmed Tag Assistant uses the same Google account. Read-only inspection of Tag Manager's container permissions showed `norbert.nica@plutushotelrevenue.com` already has **Publish** and **Has access**. No permission change or further role escalation was needed.
- After explicit approval, saved **version 2, Mews tracking - preview test**, using **Create Version**, not Publish. The version contains the six reviewed changes and the existing destination/settings. Version detail: `https://tagmanager.google.com/#/versions/accounts/6336010929/containers/241756186/versions/2`. The live version overview still showed **Empty Container is Live** with zero live tags; the saved version's Published column was empty. Nothing was deployed to the website or published to live tracking.
- Opened Preview from version 2. The resulting preview URL identified version `2` (session authorization parameters are deliberately not recorded). After connection and Continue, Tag Assistant resolved the actual container name and exposed event, variable, consent, tag-firing and outgoing-hit details. The earlier preview access error was no longer present in this test. This establishes that this saved-version preview works; it does not prove a specific cause for the earlier workspace-preview failure.
- Test flow: searched 15-16 December 2026 for two adults, viewed the City Twin rates, selected the flexible room-only rate, opened the contact/payment-details step without entering any details, returned to the summary and removed the room. No terms checkbox was accepted, no confirmation submitted and no payment attempted. Returning to the room-category list confirmed the test basket selection was cleared.
- Tag Assistant **Hits sent** showed the following events to **G-3LDR6VB2J2**: `page_view` once; `view_item_list` three times corresponding to the room list, extras list and return to the room list; and `view_item`, `add_to_cart`, `begin_checkout`, `remove_from_cart` once each. The native destination tag initially fired once; the ecommerce tag fired for the matching events. The inspected room-list hit targeted Google's collect endpoint with `view_item_list`, debug mode, room items, EUR item currency and the expected prices. No duplicate page view was observed in this single test flow.
- On the room-list event, Variables showed **Mews - Performance consent = boolean true** and **Page Hostname = app.mews.com**. Consent showed **analytics_storage Granted**, with advertising storage, advertising user data, ad personalization, functionality and personalization denied. This verifies the accepted-performance-consent path only. The already-consented booking page exposed no visible control to reopen consent preferences; no browser cookies or hidden application state were edited to force a denial test.
- At the end of this first test, refusal/revocation, website-to-Mews continuity and GA4 receipt were still outstanding. The subsequent screenshot evidence and source changes below update that status. `purchase`, `add_payment_info`, transaction IDs and final reservation value remain untested; an authorized completed-booking test is still needed for purchase verification. No main-branch merge or live tracking publication is approved by the version-save authorization.

#### GA4 receipt, declined consent and website handoff - 1 December 2026

- Norbert's Tag Assistant screenshots show `view_item_list` with **Mews - Performance consent = boolean false**, **Page Hostname = app.mews.com**, and **analytics_storage Denied**. The Mews ecommerce tag appears under Tags not fired. This supports the declined-consent gate for the observed event; it does not establish a complete accept-then-revoke test. A fired base Google tag can still send cookieless signals under advanced consent mode, so this is not evidence that all network transmission stops.
- A fresh consented preview search produced `page_view` and `view_item_list` hits for **G-3LDR6VB2J2**, with debug mode enabled. Norbert then supplied a screenshot from the **hotelelisabethmechelen.com** property's GA4 DebugView showing **page_view = 1** and **view_item_list = 1**. Receipt of those two event types is now verified by user-provided reporting evidence. Receipt of later funnel events, completed bookings and revenue is not yet verified. The screenshots do not prove that the separate cloud-browser report-access issue is resolved.
- Source inspection found that the shared booking handler used `window.open` with an undecorated URL. Google's cross-domain documentation describes decoration on a link click that reaches the document listener and warns that JavaScript navigation can interfere. The branch now creates a temporary link and activates it synchronously within the submission action, allowing document listeners to decorate the actual navigation URL. New-tab behavior, `noopener noreferrer`, date validation, guests, all five booking languages and `mewsVoucherCode` (including an empty value) are retained. The forwarding link is excluded from duplicate `booking_link` event counting; the existing consent-gated `booking_bar` event still fires once.
- Validation: production build and accessibility checks passed; all **60 localized pages and 60 booking submissions** passed the language/booking regression. A test document listener adds a synthetic `_gl` value and verifies propagation, parameter preservation and temporary-link cleanup. That is a local integration test, not a real Google session-continuity test. Consent tests also confirm that the forwarding click does not create a second booking-interest event.
- Browser QA on the local branch preview: **Check availability** with a blank voucher, promotion **Search** with the dummy text `TEST & + 20`, and **Enter** with a blank voucher each opened Mews in a new tab. Mews showed 15-16 December 2026, two adults, English and the room-category list; the destination URLs retained the expected voucher values and encoding. The dummy voucher was only used to check transport, not to verify any discount. No room was selected, guest details submitted, payment attempted or reservation created in these handoff checks.
- Actual Google `_gl` decoration and matching client/session IDs have **not** been verified through this revised website handoff. The local browser tests did not run the website under the saved version-2 preview, and those destination URLs had no `_gl`. The saved cross-domain configuration remains unpublished. End-to-end attribution requires a permitted preview session with the same draft tag on the website and Mews, or an explicitly approved live release. Do not equate the source fix or synthetic test with completed attribution QA.
- Still outstanding: accept-then-revoke behavior in Mews, actual website-to-Mews session continuity, GA4 receipt of later funnel events, and an authorized completed-booking/revenue test. No new Tag Manager version, tracking publication, main-branch merge or website deployment was performed in this pass.

Additional references: https://support.google.com/analytics/answer/10071811?hl=en ; https://developers.google.com/tag-platform/devguides/cross-domain ; https://support.google.com/analytics/answer/7201382?hl=en ; https://developers.google.com/tag-platform/security/concepts/consent-mode

References: https://support.google.com/tagmanager/answer/12324388 ; https://help.mews.com/s/article/google-tag-manager?language=en_US ; https://docs.mews.com/booking-engine-guide/integrations/ga-cross-domain-tracking ; https://docs.mews.com/booking-engine-guide/integrations/google-triggers-reference

Start with this useful guide and a small number of distinct follow-up themes selected from evidence, rather than many near-duplicate keyword pages. A standalone one-night page is not implemented yet; the itinerary is currently a section on the guide. Keep commercial hotel offers on the existing Packages page.

The existing canonical host was checked on 30 November 2026: HTTP and the HTTPS www host both resolved to https://hotelelisabethmechelen.com/ with a successful final response. No domain settings were changed. Before an approved launch: complete the content review, validate the language URLs and sitemap on the deployed host, inspect rendering/indexability in Search Console when available, and record the first measurement date. Technical build checks do not establish Core Web Vitals or actual indexing; the draft’s field performance, authenticated Business Profile consistency, backlinks and ongoing search performance still need separate verification. The live homepage baseline is recorded below. Do not promise a rank or timeline.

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

1. **Finish image and local-content approval.** Reject invented landmark architecture. Review the real museum collection and Technopolis replacements documented in `DISCOVER_MECHELEN_IMAGE_REVIEW.md`. Add hotel-team recommendations only after the team supplies or verifies them. Keep attractions separate from existing Packages.
2. **Site-wide language foundation implemented and regression checked.** All 60 routes, metadata, reciprocal alternates, internal links, legacy language requests and booking parameters passed validation. The guide’s new itinerary, questions and practical notes are translated into all five languages. Final hotel-team wording review remains part of branch approval.
3. **Continue without historical data, as authorized.** Use one destination per distinct visitor intent and avoid duplicate keyword pages. Collect new-domain evidence as it becomes available; no old-domain export is required. Ranking and volume claims remain unvalidated.
4. **Finish on-page and local technical checks.** Confirm descriptive unique titles and headings, natural internal links, image dimensions/compression, preferred domain, HTTPS/redirect behavior, crawlable navigation, robots/indexing settings, sitemap and valid factual Hotel/LocalBusiness structured data where appropriate. Check the hotel details against its actual Google Business Profile. Never invent ratings, amenities or availability for schema. Measure performance rather than assuming WebP alone establishes good Core Web Vitals.
5. **Verify measurement.** Audit consent behavior and GA4/Mews account setup. Track booking-engine clicks separately from completed reservations and revenue; validate cross-domain attribution and a permitted test flow. Do not infer completed bookings from outbound clicks.
6. **Review the complete branch and obtain Norbert's final go-ahead.** Check all five languages on mobile/desktop, CMS edits, room/package/meeting content, existing forms and all booking bars including dates, guest counts and empty/nonempty promo codes. Passing builds is necessary but not a substitute for editorial and visual review. Do not merge main before explicit final approval.
7. **Launch and verify.** Only after approval, deploy main, verify live redirects/canonicals/language pages, submit the sitemap and inspect representative pages in Search Console. Record a baseline and review queries, clicks and reservations after launch. Technical setup can be completed; rankings and organic demand require ongoing measurement and are not guaranteed.

Remaining review inputs: GA4/Mews reporting details or existing configuration evidence for completed-reservation measurement, plus final content/image approval. New Search Console data will improve subsequent optimization but is not a prerequisite for finishing this draft. The branch's language implementation and source-side booking-interest tracking are now prepared and verified independently of keyword data. Search demand and account-side measurement remain separate evidence requirements.

## Content review completed in this pass

- Verified all nine existing official visitor destinations against Visit Mechelen on 30 November 2026. The seasonal link leads to its current events and exhibitions overview.
- Added relevant access details for boat boarding, the brewery tour, palace, Beguinage, Dyle path and museum. Avoided fixed ticket prices and promises of access or availability.
- Added a complete evening to the suggested overnight plan and a compact visitor-question section, with jump navigation and localized internal links. These are editorial planning suggestions, not claims of a staff visit or a package. No FAQ rich-result claim is made.
- Added a CMS file entry for all five itinerary/question translations and editable image descriptions on attraction records. Corrected the City Twin bed text in English, Dutch and French.
- Preserved the selected imagery and tower crop. The events card now uses a sunny edit of a real Mechelen City Hall photograph. The two venue illustration drafts have now been replaced by a real museum collection image and official Technopolis photograph; final visual approval remains pending.

Visitor sources checked:

- https://www.visitmechelen.be/en/node/20/museum-hof-van-busleyden
- https://www.hofvanbusleyden.be/visits/accessibility
- https://www.visitmechelen.be/en/technopolis
- https://www.visitmechelen.be/en/st-rumbolds-tower
- https://www.visitmechelen.be/en/boat-trip-inner-dyle
- https://www.visitmechelen.be/en/het-anker-brewery-distillery
- https://www.visitmechelen.be/en/palace-margaret-austria
- https://www.visitmechelen.be/en/large-beguinage
- https://www.visitmechelen.be/en/dyle-towpath
- https://www.visitmechelen.be/en


## Final technical audit pass - 30 November 2026

- 60 production routes checked for unique titles, descriptions and canonical URLs, exactly one main heading, complete sitemap coverage, image alt attributes and working internal section targets. The existing reciprocal language/booking/consent checks remain in place.
- Homepage and city-guide main headings now explicitly name Mechelen (Malines/Malinas in the relevant languages), preserving the existing typography and layout. This is a relevance/clarity improvement, not evidence of keyword volume or a ranking promise.
- Found and fixed homepage meeting-room deep links: the selected room now follows the URL fragment, and changing room preserves the language and campaign query. Both room choices have real anchor IDs. A five-language regression checks selection and URL changes without sending a form.
- Added noindex to five old admin/test HTML pages. The two prototype pages were already noindex. All seven stay out of the public sitemap; robots.txt does not prevent Google from reading their noindex tags. This is indexing control, not an access-control mechanism.
- Converted all nine Rooftop PNGs to WebP quality 88 at their original 1448 × 1086 dimensions, retaining originals. Combined bytes fell from 18,966,122 to 1,390,652 (92.7% reduction). The homepage and meeting gallery now reference these versions.
- Below-the-fold homepage media use lazy loading. The sum of unique eagerly requested homepage image files dropped from 2,280,262 to 398,342 bytes; total unique image files referenced by the homepage fell from 6,912,985 to 4,920,276 bytes. These are source-payload measurements, not measured network speed or Core Web Vitals.
- Production CSS now includes the approved base design directly, and Google Fonts is linked from the HTML with preconnects. This removes the serial site-CSS → base-CSS → font-CSS import chain while preserving styling and font choices. Source preview styling is unchanged.
- Browser review: all five guide and homepage languages fit a 390px iframe (375px usable content width with the browser scrollbar) without horizontal page overflow. English/German guide and Dutch homepage were visually reviewed. The new headlines fit; homepage images load and slideshow runs. Desktop navigation from the homepage now selects the Rooftop meeting room correctly.
- PageSpeed’s API initially returned HTTP 429, but its official browser interface completed successfully. Live main homepage baseline on 30 November 2026: mobile Performance 93, Accessibility 90, Best Practices 100, SEO 100. Field Core Web Vitals assessment passed, with LCP 1.7s, INP 103ms and CLS 0. Lab LCP was 1.7s, TBT 0ms, CLS 0 and Speed Index 6.3s. These are measurements of the existing live main homepage, not the unpublished draft or a guarantee of search ranking. Report: https://pagespeed.web.dev/analysis/https-hotelelisabethmechelen-com/el4p1n654o5mz1kabd0ztj?form_factor=mobile
- The live report also identified image weight, render-blocking CSS, date-field ARIA and text contrast. In addition to the payload/CSS work above, removed unsupported aria-expanded attributes from native date inputs while preserving calendar controls, and improved contrast on availability/promo/consent buttons, the room introduction and footer copyright. The colours remain within the existing palette. Browser verification confirmed the calendar opens and selecting an arrival advances an invalid earlier departure to the next day; the promotion panel accepts typed text. Computed styles confirmed the revised colours. Recheck the approved deployed branch with PageSpeed; no improved draft score is claimed.

### Public business details comparison

Public sources inspected: https://www.visitmechelen.be/hotel-elisabeth and the indexed Google Hotels listing https://www.google.com/travel/hotels/entity/CgsI--DVwpnX0a_FARAB . Google’s direct retrieval returned an unsupported-browser page; the indexed listing was available through search and may be stale. This is a public listing comparison, not an authenticated Google Business Profile audit.

| Detail | Website / saved CMS | Public listing evidence | Action |
| --- | --- | --- | --- |
| Telephone | +32 15 28 84 00 | Same on Google and Visit Mechelen | Consistent |
| Address | Goswin de Stassartstraat 26/28, 2800 Mechelen | Google and Visit Mechelen hotel listing use 28 | Keep saved hotel address; owner to confirm preferred guest-facing format before external edits |
| Arrival / departure | 15:00 / 11:00 in the saved CMS and homepage | Indexed Google listing shows 14:00 / 10:00 | Norbert confirmed on 30 November 2026 that 15:00 / 11:00 are correct. Keep website times; the external listing needs correction when authorized. |
| Hotel website | hotelelisabethmechelen.com | Visit Mechelen still links to www.elisabeth-hotel.be | Old-domain redirects are already accepted as completed; a direct link update is a useful external follow-up |
| Rooms | 66 | Visit Mechelen says 66 | Consistent |

No profile edits, listing-update requests, messages, bookings or purchases have been made. No old-domain data or access is required to continue. Keyword demand, real Google indexing and completed-reservation attribution remain unverified; they must not be presented as completed by a code audit. GA4 receipt of the preview's page-view and room-list events was subsequently verified by Norbert's DebugView screenshot, as recorded above. Final owner review and explicit merge/launch approval are still required.

Validation commands added: `python3 tools/validate_seo.py` and `node tools/validate_meeting_links.cjs`. Both run in the production validation workflow alongside the existing language/booking, guide and accessibility checks.
