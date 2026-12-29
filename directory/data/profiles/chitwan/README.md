# Chitwan

Public data on Chitwan district, Nepal, with one folder for each of its seven local levels. Collected on 28 December 2026.

| Folder | Name | People | Ward offices | Schools, health, land, other offices |
|---|---|---|---|---|
| bharatpur/ | भरतपुर महानगरपालिका | 4 | none yet | not yet |
| ichchhakamana/ | इच्छाकामना गाउँपालिका | 11 | 7 | not yet |
| kalika/ | कालिका नगरपालिका | 5 | none yet | not yet |
| khairahani/ | खैरहनी नगरपालिका | 67 | 13 | yes |
| madi/ | माडी नगरपालिका | none yet | none yet | not yet |
| rapti/ | राप्ती नगरपालिका | none yet | none yet | not yet |
| ratnanagar/ | रत्ननगर नगरपालिका | 20 | 16 | not yet |

Ichchhakamana is a rural municipality (गाउँपालिका) and Bharatpur is a metropolitan city. The other five are municipalities.

## In each folder

- `office.csv`: address, phones, email, website, and population and area where found
- `people.csv`: leaders and staff, with post, phone and email
- `ward-offices.csv`: ward addresses and emails

Khairahani also has `schools-and-colleges.csv`, `health.csv`, `land-use.csv`, `other-offices.csv` and `details-with-sources.json`.

## The whole district

- `all-municipalities.csv`, `all-people.csv`, `all-ward-offices.csv`: every folder joined in one table
- `chitwan.json`: the same data as Chitwan, then each municipality, for use in code

The CSV files open in Excel or Google Sheets. An empty cell means no official page gave the value.

## Check before you rely on it

- School names were typed from a page image and need a local proofread.
- Rows marked "needs confirming" come from a search engine's copy of an official page.
- `post_en` and `what_the_post_does` are general explanations, not official job descriptions.
- Officers change at any time. The elected term ends around May 2027.
- Square kilometres in `land-use.csv` are calculated from the percentages.

Name the sources in the `source` columns if you publish this. The contacts are for public information, not for marketing or bulk messages.
