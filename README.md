# Build Plans

The shop's plan library: https://creekdawg12.github.io/build-plans/

One page of covers. Tap a cover and its PDF opens. Every card carries a status (Idea, Plan ready, In build, Done), and a plan with no PDF here says why.

## How it works

- `index.html` is the whole page: markup, styles and script. There is no build step.
- `plans.json` is the list. The page draws itself from that file every time it loads, so a change to the list is a change to the site.
- `pdf/` holds the PDFs, `covers/` the card pictures, and `fonts/` the two typefaces (Anton and Fira Sans, the same ones the newer plan covers use).
- `tools/` has two small helpers for adding a plan.

GitHub Pages serves the `main` branch as it is. A push to `main` is a release.

## Adding a plan

1. Check that the PDF is fit to be public. See "Before a PDF goes up" below.
2. Copy it in with a lossless shrink:
   `python3 tools/add_pdf.py "The Plan - Rev A.pdf" the-plan-rev-a`
3. Cut a cover from one of the plan's own images:
   `python3 tools/make_cover.py hero.png the-plan`
4. Add an entry to `plans.json`. Copy a neighbor and change the words.
5. Set `"updated"` at the top of `plans.json` to today's date.
6. Commit and push. The page picks it up in a minute or two.

### What goes in an entry

| Field | What it is |
| :- | :- |
| `id` | Short name with hyphens. It must be unique. `#id` on the end of the site address opens that plan. |
| `title` | The name on the cover. |
| `subject` | One short line under the title. Keep it under about 45 characters. |
| `blurb` | Two or three sentences for the details sheet. |
| `group` | One of the `groups` at the top of the file. |
| `status` | `idea`, `plan`, `build` or `done`. |
| `rev`, `date` | The revision and its date as `YYYY-MM-DD`. Newest plans sort first. |
| `cover` | Path to the card picture. Leave it out if there is none. |
| `coverNote` | Words for the dashed frame when there is no picture, such as "Cover photo needed". |
| `specs` | Three to five short facts, shown as chips. |
| `files` | The PDFs: `label`, `href`, `pages`, `mb`. The first one opens when the cover is tapped. |
| `hold` | For a plan with no PDF here: one line saying why. |
| `pages` | Page count for a plan with no file here. |
| `links` | Outside links: `label`, `href`. |

### Where a card lands

- It has `files`: the top rack, newest first.
- It has `hold` and no files: "Plans without a PDF here".
- It has neither: "Builds and ideas".

## Changing a status

Change one word: `"status": "plan"` to `"status": "build"`. A status that nothing uses stays off the filter bar, so "Done" appears the first time a plan is marked done.

## A new revision

Add the new PDF, point the entry's `href`, `rev`, `date`, `pages` and `mb` at it, and delete the old file from `pdf/`. Old revisions stay in the shop folder, not here.

## Before a PDF goes up

Everything in this repo is public. Before a plan is posted, check all of it, not just the pages you can read:

- **Text and drawings.** No owner name, no address, road, coordinates or parcel lines, no maps or aerials of a home site. Title blocks on drawing sheets count.
- **Embedded files.** Plans often carry their source scripts, CSV and CAD files. `tools/add_pdf.py` lists them. Open them and look.
- **Metadata.** Author, Creator and Keywords travel with the file. The helper prints them.
- **Other people's work.** No purchased plans, and no photos from the web or vendor pages. Link to the source instead.

A plan that does not pass still gets a card. Give it a `hold` line and leave the file out.

## Size

GitHub Pages allows a published site of up to 1 GB. The PDFs here total about 31 MB. The shrink in `tools/add_pdf.py` only repacks a file, so image quality is untouched.
