# How to Publish Proceedings to IEEE

First, you prepare it, similar to how it's done in previous years.
Copy the files tracked by Git in the directory of the previous year
  and update these values in the copy:

- `date.txt`: the date of the conference, as `YYYY-MM-DD`
- `location.txt`: the city and the country
- `isbn.txt`, `issn.txt`, `ieee-part.txt`, `ieee-record.txt`:
  the numbers assigned by IEEE, or `N/A` if there is none
- `book.tex`: both years in the footer (`/YY/` and `YYYY IEEE`),
  and the `\index` and `\paper` entries
- `cover.tex`: the picture of the city from `cfp/`, the year on the spine,
  the ordinal number, the month, the year, the place, and the editors
- `parts/title.tex`: the ordinal number, the year, the place, the date,
  and the editors
- `parts/copyright.tex`: the year
- `parts/orgs.tex`: the program committee and the organizers
- `parts/partners.tex`: the partners, with logos from `images/partners/`
- `parts/preface-org.tex`, `parts/preface-program.tex`: the entire text
- `aspell.en.pws`: the new names that the spell checker doesn't know
- `README.md`: the year in the title

Put the PDF of each paper into `papers/`,
  named after the first argument of its `\paper` entry.

Then, you `make` it.
You should get a .zip file.

Then, send it here to IEEE, using
[this form](https://mft.ieee.org/conferences_events/ConfPubFileUploadUI/).
