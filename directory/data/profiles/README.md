# Local level profiles

One file for each local level: schools, colleges, health, police, fire service and land use, each figure with its source and year. The first is Khairahani, Chitwan.

- `khairahani.json`: the figures.
- `khairahani-schools.csv`: 48 schools and 4 colleges with level and ward. The names were typed from the page image of the municipality's profile and need a proofread by someone local. `name_en` is filled only where a local contributor gave the name; so far five schools.
- `khairahani-people.csv`: 15 elected leaders and the 52 staff the municipality's site names, with post, phone and email as published there. `post_en` and `what_the_post_does` are general explanations written for this file, not the site's own job descriptions. Ward emails belong to the ward office.

A figure that no official page gives is left out and the note says so. These files are not shown on the directory page.

## Keeping it current

Elected posts change every five years and officers can move at any time. `directory/scripts/check_profile.py` compares the profile with the municipality's staff and elected pages, and lists recent news headlines as leads. `.github/workflows/check-profiles.yml` runs it once a month and opens an issue when something changed. Neither edits data: a person confirms the change on an official page first.
