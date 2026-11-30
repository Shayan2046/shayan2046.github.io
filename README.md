# My website — how to edit it

Everything you need to change is in **`index.html`**, inside the block that starts with
`✏️ YOUR CONTENT` and ends with `END OF CONTENT`. You don't need to touch anything else.

## Common edits

- **Your photo:** put a square-ish photo in the `images` folder as `me.jpg`
  (or change `photo: "images/me.jpg"` to match the file name). If no photo is found, your initials are shown instead.
- **Links:** fill in `email`, `github`, `scholar`, `linkedin`, `letterboxd`. Set one to `""` to hide its button.
- **About me:** each line in quotes inside `about: [ ... ]` is one paragraph.
- **News:** each `{ date: "...", text: "..." }` line is one news item. Newest first.
- **Education / Experience:** each `{ ... }` block has `title`, `place`, `dates` and an optional `details`.
- Empty any list (`news: []`) and that whole section disappears.
- **Publications:** copy a whole `{ ... },` block and change the values. Newest first.
  - `image`: a teaser picture in the `images` folder (about 16:10 looks best). Leave `""` for none.
  - `paper`, `project`, `code`: links. Leave `""` and the button disappears.
  - `award`: optional highlight such as `"Oral"` or `"Best Paper"`.

## Rules that keep it from breaking

1. Text goes inside double quotes: `"like this"`.
2. If your text itself needs a double quote, write `\"`, or use single quotes `'` inside instead.
3. Every item in a list ends with a comma.

## Preview

Double-click `index.html` to open it in your browser. Refresh after saving changes.
The button in the top-right switches between dark (default) and light; it remembers each visitor's choice.
