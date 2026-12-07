# Notes for Claude sessions working in this repo

This is the shop's build plan library, live at https://creekdawg12.github.io/build-plans/. Read `README.md` first. It covers how the page works and how a plan is added.

## Ground rules

- **One file site.** `index.html` holds the markup, styles and script. No build step, no framework, no outside requests: the fonts are served from `fonts/`.
- **`plans.json` is the only list.** Never hard-code a plan into `index.html`. Adding, moving or relabeling a plan is an edit to `plans.json`.
- **The page is public, and so is this repo.** It does not show the owner's name and neither do the PDFs posted here. Keep it that way unless he asks. That covers page copy, commit messages, this file, PDF text, drawing title blocks, PDF metadata and the files embedded inside a PDF.
- **Screen every PDF before it goes up.** Follow "Before a PDF goes up" in the README. Scan the text, look at the images (read the text inside raster drawings too), list and open the embedded files, and read the metadata. Anything that shows a home site, a name, or someone else's plans or photos stays out. When in doubt, add the card with a `hold` line, leave the file out, and ask him.
- **Do not edit a plan's content to make it pass.** A scrub of the Author or Creator metadata is fine. Changing a page is his call.
- **The look follows the plan covers.** Navy band, white Anton title in capitals, green rev line with `|` between the parts, amber series line, dashed frame where a picture is missing. Colors are the ones in the shop folder's build plan style guide. Two columns on a phone. Keep the look unless he asks for a change.
- **Writing style for anything he reads** (page copy, README, card text, commit messages): no em dashes or en dashes, numeric ranges as "x to y", plain words, short sentences.

## Card text

- `title` is the name on the plan's cover. `subject` is one short line, about 45 characters at most, or it runs to three lines on a phone.
- Take `blurb` and `specs` from the plan's own cover and brief. Do not invent a number.
- Set `status` from what he has said. A finished PDF is `plan` until he says the build has started.
- A plan made in a chat is not here until its PDF is in the shop folder's Build Plans directory. Until then its card carries a `hold` line.

## Testing a change

There is no test suite. Before pushing, serve the folder (`python3 -m http.server`, not `file://`, or the `plans.json` request fails) and check in a headless browser:

- every card draws, no console errors, no broken images
- phone widths from 320 to 430 px: two columns, no sideways scroll, in light and dark
- a status chip, the kind menu and the search box each narrow the list, and "Show every plan" resets it
- a cover with one PDF links straight to it; "Details" opens the sheet; a card with no PDF opens the sheet
- `#some-id` on the address opens that plan's sheet
- every `href` in `plans.json` points at a file that exists

Look at a screenshot, not only the numbers.

## After pushing

Check the Actions tab for "pages build and deployment", then load the live page and open one PDF.
