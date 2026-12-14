# Basic Shiny for Python app (Shinylive)

A small [Shiny for Python](https://shiny.posit.co/py/) app that runs entirely in the
browser with [Shinylive](https://shiny.posit.co/py/docs/shinylive.html) — no server needed.

**Live app:** https://wbeeckman.github.io/example/

## Run locally

```bash
pip install -r requirements.txt
shiny run app/app.py            # regular Shiny server
```

Or as a static Shinylive site:

```bash
shinylive export app site
python3 -m http.server --directory site 8008
```

Then open http://localhost:8008.

## Deploy

`.github/workflows/deploy.yml` exports the app with shinylive and publishes it to
GitHub Pages on every push to `main`. Enable it under
**Settings → Pages → Source: GitHub Actions**.
