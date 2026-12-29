# Local level profiles

One folder for each district, and inside it one folder for each local level. The first is [Chitwan](chitwan/).

A figure that no official page gives is left out. These files are not shown on the directory page.

## Keeping it current

`directory/scripts/check_profile.py` compares Khairahani's profile with the municipality's staff and elected pages, and lists recent news headlines as leads. `.github/workflows/check-profiles.yml` runs it once a month and opens an issue when something changed. Neither edits data: a person confirms the change on an official page first.
