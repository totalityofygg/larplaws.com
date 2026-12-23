# larplaws.com

The public LAWS rules site. Plain static HTML: no server code, no database, nothing to install on production.

## Layout

```
/srv/larplaws.com/
├── webroot/          ← the web server's document root (generated — don't edit by hand)
├── content/          ← the rules, as Markdown (a copy of the Obsidian vault, minus _design-notes)
├── tools/
│   ├── build.py      ← turns content/ into webroot/ (Python 3, standard library only)
│   ├── template.html ← the page layout every rules page uses
│   └── static/       ← CSS, JS and favicon, copied to webroot/assets/
└── README.md
```

Anything outside `webroot/` is never served.

## Updating the rules

1. Edit the rules in Obsidian as usual.
2. Rebuild, pulling the latest from the vault:

   ```
   cd /srv/larplaws.com
   python3 tools/build.py --src "~/Documents/Neuromancer/Larp Laws"
   ```

   This copies every `.md` file into `content/` (skipping folders that start with `_`, like `_design-notes`) and regenerates `webroot/`. It also lists any links that point at pages that aren't published; those show as plain text on the site.

3. Preview locally (optional):

   ```
   cd webroot && python3 -m http.server 8000
   ```

   then open http://localhost:8000.

4. Commit and push:

   ```
   git add -A && git commit -m "Update rules" && git push
   ```

5. On production: `git pull`. That's the whole deploy.

To rebuild from `content/` without re-copying the vault, run `python3 tools/build.py` with no arguments.

## Images

Put images anywhere in the vault except folders starting with `_` (a top-level `images` folder is tidiest). Both kinds of image link work:

- Obsidian's own: `![[skull.png]]`, or `![[skull.png|300]]` for 300 pixels wide.
- Standard Markdown: `![A deer skull](images/skull.png)`, or `![A deer skull|300](images/skull.png)`.

The build copies them into `webroot/images/` and reports any image it can't find. Write a short description where you can (the second form, or `![[skull.png|A deer skull]]`): screen readers read it aloud.

## How pages become URLs

- Folder number prefixes are dropped: `01-the-basics/effects.md` → `/the-basics/effects/`.
- A folder's `index.md` is the section page: `/the-basics/`.
- The sidebar order comes from each page's `order:` front-matter, and the section name from its `index.md` title.
- Links between `.md` files are rewritten to site URLs, including `#heading` anchors.
- Obsidian callouts (`> [!note] Title`, `> [!question] Open`, …) become styled boxes.

## Web server

Point the document root at `/srv/larplaws.com/webroot`. Every page is a folder with an `index.html`, so default directory-index settings work as they are (nginx `index index.html;`, Apache `DirectoryIndex index.html`).
