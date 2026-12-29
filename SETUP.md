# VocaMinder location master data - nationwide update

## Data

- 28 states and 8 union territories, 790 district entries, LGD snapshot 2026-12-08.
- Source: Ministry of Panchayati Raj, Local Government Directory,
  https://lgdirectory.gov.in/
- Snapshot archive mirror: https://ramseraph.github.io/opendata/lgd/archives/
  (states.08Dec2026.csv.7z, districts.08Dec2026.csv.7z).
- The district count is specific to that snapshot, not a guarantee of
  live administrative boundaries. This retains LGD districts rather
  than adding extra subdistricts/cities (e.g. Puducherry has two LGD districts
  in this snapshot).
- Original Tamil Nadu IDs and display labels remain identical; its original
  advertisement settings, debug/release branches and config.json are unchanged.
- Other states have no new per-state advertising override. No change to global
  ad configuration or campaign inventory is made by this update.

## Names and languages

Each state uses a regional label language, distinct from a user's chosen voice
language. The `language` field is existing regional metadata, and
`localNameLanguage` explicitly tags the script/language of `localName`.
Neither should be used to restrict a user's chosen speech language.
The app currently supports only Tamil and English voice recognition.

Use English names and stable IDs for identity, lookup, folders and analytics.
Use native-script names for display when appropriate. English labels remain
available everywhere. Some regions have many distinct mother tongues; the
single-label field uses a regional or shared official language, not a claim
that everyone in the region speaks that language. Examples:
- Tamil Nadu and Puducherry: Tamil; Andhra Pradesh and Telangana: Telugu;
  Karnataka: Kannada; Kerala and Lakshadweep: Malayalam.
- Maharashtra: Marathi, Gujarat: Gujarati, Goa: Konkani (Devanagari),
  Punjab and Chandigarh: Punjabi (Gurmukhi).
- Assam: Assamese, Odisha: Odia, West Bengal and Tripura: Bengali,
  Sikkim: Nepali, Manipur: Manipuri (Meitei Mayek).
- Hindi is the initial shared label for several multilingual northern and
  central regions, Andaman and Nicobar Islands, and Ladakh. Urdu is the
  initial shared regional label for Jammu and Kashmir.
- Arunachal Pradesh, Meghalaya and Nagaland use shared English place-name
  labels rather than asserting an arbitrary single indigenous language.
  Mizoram uses the same Latin-script place-name spellings in a Mizo locale.

Reference on the choice of regional/official languages: Supreme Court
judgment of 15 April 2025, table on page 19:
https://api.sci.gov.in/supremecourt/2024/24812/24812_2024_12_1501_60900_Judgement_15-Apr-2025.pdf
Ladakh multilingual regulation:
https://www.legislative.gov.in/static/uploads/2025/12/7c8dd73e299a8119c9b22babf0bc1008.pdf

Local labels are curated draft translations/transliterations from the English
LGD names, not a verified official native-script LGD dataset. Review with
native speakers or official district sources before broad regional release.
`localNameStatus` distinguishes existing, regional-draft, shared-english,
local-latin and reviewed. UTF-8 JSON is required. Future alternate scripts and
district-specific languages can be supported in a later schema if needed.

## Updating the repository

1. Back up your current checkout and sync the main branch.
2. Extract this package into a separate temporary folder. Compare the files
   with the latest checkout before copying (especially the Tamil Nadu
   advertisement configuration, which is preserved from the supplied ZIP).
3. Copy the files into the existing repository (not a newly nested folder).
   Do not delete unrelated files and do not overwrite .git.
4. Run: python tools/validate_catalog.py
5. Review the changes on a feature branch and merge to main normally.
6. The app continues using the same GitHub URLs with its normal cache refresh.
   Apply the accompanying 4B1 Android patch for remote-authoritative behavior.

## Schema v1 completeness

All 36 state/UT records are in india/states.json. Each state has an
india/<state-id>/districts.json file. Each complete catalog has
`catalogComplete: true` and `recordCount` equal to the length of its array.
Update recordCount whenever adding or removing records. Keep IDs stable even
when display spelling changes: LGD codes are persistent matching aids, not
substitutes for existing IDs. Check all changes to district boundaries against
official administrative data; do not silently retire an ID used by a profile,
an advertisement, or analytics. A new approved district can be added without
an APK update for location selection; reporting support for remote-only IDs
is planned separately. No live GitHub changes have been made by this package.
