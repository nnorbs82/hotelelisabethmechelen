# Discover Mechelen image provenance and review

Updated 30 November 2026. Branch: `discover-mechelen`. Not approved for launch.

## Selected assets

| Asset | Origin | Review status |
| --- | --- | --- |
| `images/elisabeth/attractions/st-rumbolds-tower-sunny.webp` | AI-assisted summer/weather edit of the Laura Paredis photograph licensed through Pexels | Full-height tower beside the Grote Markt in sunshine. Replaces the rejected gloomy photograph. Retained as selected after Norbert asked to move on to the next stage. |
| `images/elisabeth/attractions/hof-van-busleyden.webp` | Text-generated illustration | Draft only. Arcade details and courtyard arrangement are approximate, not verified as a documentary view. |
| `images/elisabeth/attractions/technopolis.webp` | Text-generated illustration | Draft only. Entrance/signage differ from the reference photograph; must be corrected or replaced before an accurate-location launch. |
| `images/elisabeth/attractions/mechelen-city-hall-sunny.webp` | AI-assisted lighting edit of Ayman Elkandoussi’s real Mechelen City Hall photograph, Unsplash licence | Replaces the approximate generated streetscape on the What’s on card. Actual facade, flags, flowers and viewpoint retained; weather/lighting edited. |

All selected assets are local WebP files. The two remaining text-generated venue images have translated alt text describing them as AI visualisations. The events card now has translated descriptions of the photographed city hall. The tower alt text describes the full-height view and its actual surroundings. The earlier CC BY-SA photos and their associated credit records have been replaced, so the conditional photography-credits section is no longer rendered. The five pre-existing hotel-provided attraction images were not changed or relicensed. Removing photographer attribution is not a claim that AI imagery proves first-hand local experience.

The initial text-generated tower was rejected because it invented architecture. The later public-domain-photo restoration was also rejected because it showed only the crown and belfry. The unedited full-height photograph was then rejected for its gloomy winter appearance. These versions are superseded by the sunny photo-based edit below. Do not present the remaining approximate illustration drafts as verified photographs of the venues.

## Selected tower source

- Source: https://www.pexels.com/photo/townhouses-on-square-in-city-13095192/
- Photographer: Laura Paredis.
- Source date: 4 August 2022; location listed as Mechelen, Belgium.
- Original download: https://images.pexels.com/photos/13095192/pexels-photo-13095192.jpeg?cs=srgb&dl=pexels-laura-paredis-1047081-13095192.jpg&fm=jpg
- Licence checked 30 November 2026: https://www.pexels.com/license/ allows website use, modification and use without attribution. No guest-facing credit is required. Source retained here for provenance.
- Changes: built-in image generation edited the source into a sunny early-summer scene with blue sky, warm illumination and green foliage, removing foreground figures and parked cars. The real photograph anchors the full-height tower, viewpoint and surrounding facades. AI editing may alter fine details; this is an edited photograph, not an unmodified documentary capture. Output 1536 × 1024, converted to WebP.
- Presentation: the 3:2 photograph fills the existing 4:3 card, anchored to the left. Only the right side of the square is cropped; the entire vertical photograph remains visible. Tower hover enlargement is disabled so its base and crown stay in view. The new filename avoids reusing either rejected image from browser cache.
- The source records actual architecture and the square. The edited weather, foliage, people and street presentation are illustrative and do not establish current conditions or access arrangements.

## Selected tower edit prompt

Use case: lighting-weather. Edit target: the supplied actual photograph of St Rumbold's Tower and Grote Markt in Mechelen. Create a beautiful, bright, inviting early-summer travel photograph for an elegant hotel website. Transform the gloomy flat winter atmosphere into a clear sunny day: a clean rich natural BLUE SKY, no overcast haze, warm direct late-morning SUNSHINE illuminating the limestone tower and historic facades, believable light and crisp soft-edged shadows, bright exposure without blown stone highlights. Existing trees have fresh green summer leaves, restrained and not hiding the tower base. Remove the foreground seated people and distracting parked cars, retain a few unobtrusive distant pedestrians in light summer clothes for real-life scale. Preserve EXACT actual architecture, the tower's distinctive flat crenellated crown, proportions, all windows, buttresses, masonry patterns, neighboring stepped gables, facade order and existing street perspective. This is a photographic weather/season edit, NOT a new imagined building. Keep the camera position and 3:2 landscape framing, with the FULL TOWER from street-level base through crown and flags visibly inside the image, plenty of sky above and paving below; do not crop any part of the tower. Tower remains in the left third as in the photo so it fits a left-anchored 4:3 website card. Natural authentic limestone texture and believable colors, crisp professional photography, no dark grey grading, no HDR, no oversaturation, no dramatic fantasy lighting, no added architecture or landmarks, no text overlay or watermark.

## Generation prompts for original illustration drafts

Mode: built-in image generation tool. No API/CLI fallback was used. The selected tower uses the source photograph as an edit target; the museum and Technopolis drafts were generated from text. The former streetscape illustration is superseded by the photo-based city-hall edit.

### hof-van-busleyden

Use case: photorealistic-natural. Create a new original landscape 4:3 photorealistic editorial travel image of the actual Museum Hof van Busleyden courtyard in Mechelen, Belgium, for an elegant hotel visitor guide. Preserve its distinctive red brick and pale limestone late Gothic city palace identity: steep grey slate roof with modest little pitched dormers, slender pale stone window mullions and diamond leaded glass, open upper arcade of rounded arches on pale columns with ornate openwork stone balustrade, lower arched passages opening into the courtyard. A calm slightly oblique visitor-level view across the courtyard towards the arcade, architectural facade dominant, no imagined castle moat, fountain or extra turrets. Wide enough to show roof and courtyard together. Soft bright early summer morning, authentic weathered brick texture and pale stone tracery, a small natural border of green planting, realistic shadows. Refined travel photograph quality, optically plausible perspective, natural colors, no overprocessed HDR or illustration look. No people in foreground, no writing, no graphic overlay, no watermark, no credits. Original independently composed scene, not an edit or facsimile of any particular photograph.

### technopolis

Use case: photorealistic-natural. Generate a new original photorealistic landscape 4:3 exterior travel image of the recognisable Technopolis science centre entrance in Mechelen, Belgium. The factual defining architecture is a contemporary low pale grey block-clad building with glass entrance, and the distinctive tall vivid magenta conical tower at its left: lower cone clad in vertical magenta ribs and upper tapering section formed of open magenta metal circular rings and uprights, ending in a small metallic finial. Show a plausible visitor-eye-level three-quarter entrance view, step back enough to fit the entire cone with sky margin, forecourt and some restrained natural greenery; no made-up theme park rides or science fiction exhibits. Main building sign uses the word TECHNOPOLIS in bold dark lettering, no other readable text. Bright welcoming spring daylight, soft clouds, subtle warm tone matching a boutique hotel destination guide, truthful material texture, sharp natural architectural photography. A few tiny distant people may give scale but no prominent faces. No overlay text, border or watermark. A fresh independent composition; do not copy any existing photo's framing, clouds, people or shadows.

### mechelen-ijzerenleen (superseded; no longer used)

Use case: photorealistic-natural. Create an independently composed photorealistic landscape 4:3 travel image of the historic IJzerenleen in central Mechelen, Belgium, suitable for a sophisticated hotel city guide. Visitor-eye-level view along the broad cobbled street with an authentic sequence of narrow Flemish historic facades in warm brick and pale cream stone: stepped gables, ornate curved baroque gables, stone window surrounds and tall windows. Restrained cafe terraces with plain folded parasols and some flower planters. The unmistakable pale stone square flat-topped St Rumbold's Tower can be seen above the rooftops in the distance; keep geographic perspective credible and do not move the tower into the foreground. Gentle bright late-spring afternoon light, quiet everyday atmosphere with a few tiny distant pedestrians, convincing weathered stone and brick textures, natural perspective and colors. Beautiful yet ordinary real-city mood, no fabricated festival decorations, no Christmas stalls, no canals or bridges in this street, no impossible fantasy architecture. Avoid prominent shop names or readable lettering, no overlay text, border, watermark or credits. Fresh composition rather than recreating an existing photograph.


## Selected city-hall source and edit

- Source: https://unsplash.com/photos/beige-concrete-structure-eeJ9A1nrJ3Q
- Photographer: Ayman Elkandoussi; photo page identifies Mechelen, Belgium, published 25 June 2019.
- Download: https://images.unsplash.com/photo-1561458175-ba8d805e7c32?auto=format&fit=max&w=1600&q=90
- Licence checked 30 November 2026: https://unsplash.com/license permits commercial website use and modification without required attribution. Source is recorded here, with no guest-facing credit added.
- Subject: Mechelen City Hall on the Grote Markt, used as a general city image for What’s on in Mechelen. It is not presented as a current event photograph.
- Edit: built-in image generation lifted the dark exposure, replaced the teal grading with natural blue sky and bright sunlight, and retained the real photographic viewpoint and facade arrangement. It is an edited photograph; fine detail may change. Output 1448 × 1086, WebP quality 87, approximately 316 KiB.
- Prompt: “Use case: lighting-weather / restrained photographic color correction. Edit this REAL photograph of Mechelen City Hall for an elegant hotel visitor guide. Preserve the exact composition, building geometry, carved Gothic facade, window shapes, statues, flag placement, lamp posts, flowers and every architectural feature. Do not invent, reconstruct, extend or relocate architecture. Make the existing daylight brighter and more welcoming: clear natural blue sky rather than teal, warm late-morning sunlight, lifted shadow detail on the beautiful stone facade, neutral true-to-life stone color, healthy natural flower colors. A realistic high-quality travel photograph on a sunny day; subtle and believable. Keep the same 4:3 landscape framing. No added people, graphics, labels, watermarks or text. No HDR, exaggerated saturation, fantasy lighting or new objects. Return only the edited photograph.”

## Remaining image blockers

Hof van Busleyden and Technopolis are still approximate drafts, not launch-approved venue photographs. Searches of Pexels, Unsplash and Wikimedia Commons did not identify a suitable verified contemporary exterior photograph that permits use without attribution. The checked Commons exterior photographs require CC BY or CC BY-SA credits; the public-domain Busleyden building images found were historical drawings/photographs. Unrelated buildings and archival views have not been substituted.

Technopolis offers its own images on condition that Technopolis is clearly mentioned (https://www.technopolis.be/en/press/). That is not an unconditional no-attribution licence, so no official image has been copied under that assumption. A hotel-owned photograph or an appropriate licensed image/permission is needed to meet the current brief. AI editing of an attribution-bearing photograph would not remove its licence conditions. No photographer, attraction or hotel colleague has been contacted.
