# Zubayer Ahmad portfolio

Static site: plain HTML, CSS and JavaScript. No framework, no npm packages, no build step on the server.

| Path | What it is |
|---|---|
| `src/gen.py` | Page content (text, sections, projects). Edit text here. |
| `src/style.css` | All styles. Neon dark is default; light look via the header toggle. |
| `src/monitor.js` | NanoSense animated vitals monitor (simulated signals). |
| `src/build.py` | Writes `site/index.html` (SEO head, JSON-LD), `sitemap.xml`, `robots.txt`, `404.html`, and `preview.html`. |
| `site/` | **The folder that gets deployed.** Already built; commit it. |

Rebuild after any edit (Python 3, no packages needed):

```
python src/gen.py && python src/build.py
```

## 1. Set the domain (one line)

`SITE_URL` in `src/build.py` is a **placeholder**: `https://zubayer-ahmad.vercel.app`.
It feeds the canonical URL, Open Graph and Twitter tags, JSON-LD, `sitemap.xml` and `robots.txt`.
After the first Vercel deploy, put the real address there (or run `SITE_URL=https://your-domain python src/build.py`), rebuild, commit, push.

## 2. Put it on GitHub

1. Create a new repository (for example `portfolio`). Public or private both work with Vercel.
2. Upload this whole folder (`src/`, `site/`, `README.md`, `.gitignore`).
   `preview.html` and zip files are ignored on purpose.

## 3. Deploy on Vercel

1. vercel.com > Add New > Project > import the repository.
2. Settings:
   - Framework Preset: **Other**
   - Root Directory: **site**
   - Build Command: leave empty (toggle Override on and leave it blank)
   - Output Directory: **.** (or leave empty; with no build command Vercel serves the root directory)
   - Install Command: leave empty
3. Deploy. `site/vercel.json` adds security headers and cache rules; `site/404.html` is the not-found page.
4. Copy the address Vercel gives you, set it as `SITE_URL` (step 1), rebuild and push. Vercel redeploys automatically.

## 4. After it is live (SEO)

1. Google Search Console > Add property > URL prefix > your Vercel address > "HTML tag".
   Copy only the `content="..."` value and rebuild with `GSC_CODE=that_value python src/build.py`, push, then press Verify.
2. In Search Console > Sitemaps, submit `sitemap.xml`.
3. Put the site link on LinkedIn (Contact info and Featured), the GitHub profile README, the CV,
   and the PlantSense AI and NanoSense footers. Links from those pages help your name rank.
