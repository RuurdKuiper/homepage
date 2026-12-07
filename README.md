# Homepage
Academic homepage of dr. ir. Ruurd Kuiper

## Run locally

Install dependencies once after checkout or after Gemfile changes:

```bash
export PATH="$HOME/.rbenv/versions/3.2.4/bin:$PATH"
bundle config set --local path 'vendor/bundle'
bundle install
```

```bash
./run-local.sh
```

Then open `http://127.0.0.1:4000/`.

## Layout previews

Three alternative layouts reuse the existing Jekyll page content and assets:

- [Cinematic portfolio](http://127.0.0.1:4000/preview/cinematic/)
- [Personal dashboard](http://127.0.0.1:4000/preview/dashboard/)
- [Editorial portfolio](http://127.0.0.1:4000/preview/editorial/)

Use the top switcher to compare layouts. Navigation stays within the selected
preview, and switching layouts preserves the section you are viewing. The previews
are marked `noindex`; the current homepage keeps its existing design. No new
dependencies are required.

All four versions read the same content in `_includes/content/`. Edit those files
to update the homepage, publications, presentations, teaching, or academic
background everywhere. The `_pages/` files retain the existing URLs and metadata.
Projects live in `_data/projects.yml`; add or edit a project there, including its
image and links, and both the current site's project list and all previews update
on the next Jekyll build. Set `featured: true` to show a project in the previews'
selected-work section. Keep the newest project first for the dashboard shortcut.
Portrait, bio, and profile links come from `author` in `_config.yml`. Assets remain
in their existing locations; replacing an asset updates every version using it.

These are local design alternatives, with no change to the primary navigation or
homepage layout. Do not place unreleased manuscripts in the source tree: Jekyll
copies static files into its output.

Optional (enable LiveReload):

```bash
USE_LIVERELOAD=1 LIVERELOAD_PORT=35740 ./run-local.sh
```

## Malaria AI practical downloads

Course materials live in `files/teaching/malaria-ai/`. The instructions and source
attribution are tracked; GeoTIFFs and generated release packages are ignored by
Git. The entire materials folder is excluded from the Jekyll build.

Only the lower-resolution practical is retained. To rebuild the student download
with all 26 lower-resolution, incidence-only GeoTIFFs in the local `data/` folder:

```bash
python3 scripts/package-malaria-practical.py
```

The retained teaching copies average valid band-1 pixels in 3 × 3 blocks of the
original data, preserving all 26 years, geographic bounds, CRS and no-data. The
mask and confidence interval bands are omitted. These teaching averages are not
weighted by population. High-resolution originals and the full-resolution archive
have been removed.

The verified `malaria-ai-practical-small.zip` and its SHA-256 checksum are written
to `files/teaching/malaria-ai/releases/`. The ZIP extracts to `practical/` so that
the relative paths in the student prompts work. Upload both files as assets of the
`malaria-ai-practical-2026` GitHub Release. GitHub's automatic source archives omit
the data. The practical download appears beside **LLMs for Biostatistics Research**
in `_includes/content/presentations.md`.

## Visitor analytics

GoatCounter collects statistics at <https://ruurdkuiper.goatcounter.com>.
There is no public counter or embedded dashboard. Tracking loads only for
production builds on `ruurdkuiper.com` and `www.ruurdkuiper.com`; local builds and
the design previews are excluded. GitHub Pages uses production builds. For a
manual deployment, build with `JEKYLL_ENV=production bundle exec jekyll build`.

In GoatCounter settings, set **Dashboard viewable by** to **logged in users**.
Keep collection of individual pageviews disabled, and enable location collection
for country statistics. These are account settings, not controlled by this repo.

To exclude your own visits after deployment, open
<https://ruurdkuiper.com/#toggle-goatcounter> and confirm that the popup says your
browser is blocked. Reload if no popup appears. Repeat on each browser/device
you use, and after clearing site storage. The link toggles exclusion, so opening
it again may re-enable counting. Alternatively, configure **Ignore IPs** in
GoatCounter's tracking settings (IP changes require updating that list).

Verify new visits appear while signed in to GoatCounter, and that the dashboard
does not reveal statistics in a signed-out private window. Ad blockers may block
analytics, so counts are approximate. The visitor-facing notice is at `/privacy/`.
