# Extra Cheddar website

A plain static site. No frameworks, no installs. Python 3 builds it.

## Folders
- `src/tools/` the 17 tools, one HTML file each
- `src/articles/` articles as `.md` files (header lines, blank line, then the text)
- `build.py` page text, pillars, About and Disclosures, and the build itself
- `site.css` the look of the non-tool pages
- `public/` the finished site. This is what gets published.

## Update the site
1. Edit a file in `src/` (or `build.py` for About, Disclosures, tool descriptions).
2. Run `python3 build.py`. It prints warnings for blanks you still need to fill.
3. Commit and push. The host rebuilds and publishes on its own.

## Add an article
Create `src/articles/my-article.md`:

    title: The title
    description: One sentence for search results.
    date: 2026-12-10
    pillar: Earn
    tool: first-return

    Body text. ## for headings, **bold**, [links](/tools/first-return/), - lists, | tables |.

`tool:` is optional and adds a "Try the tool" box. Pillar is Earn, Keep, Grow or Save.

## Add a tool
Put the HTML file in `src/tools/`, then add its slug to `TOOLS` (one-line description) and to a pillar in `PILLARS` in `build.py`.

## Publish (Cloudflare Workers, static assets)
The `wrangler.jsonc` file tells Cloudflare to publish the `public` folder. In Cloudflare, build command: empty. Deploy command: `npx wrangler deploy`.

## Publish (other hosts: Cloudflare Pages or Netlify)
1. Create a free GitHub account and a new repository. Upload this whole folder.
2. In Cloudflare Pages or Netlify, choose "Connect to Git" and pick the repository.
3. Build command: `python3 build.py`. Output folder: `public`. (Or skip the build and publish the committed `public` folder as is.)
4. Add the custom domain extracheddar.com in the host's settings and follow its DNS steps at your domain registrar.
5. Turn on HTTPS (automatic on both).

## Before launch
- Run `python3 build.py` and read the warnings.
- Final About wording ("Who's behind it") depends on how the host is credited.
- Newsletter signup: paste the embed where `NEWSLETTER` is marked in `build.py` (home page).
- Set `AFFILIATES_LIVE = True` only when an affiliate link goes live.
- Add the 12 remaining launch articles as they are written.
