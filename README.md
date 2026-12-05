# NOKTO — Open engineering

Static portfolio for eight public MIT-licensed projects. Each project has an independent URL and share image. The underlying project repositories remain unchanged.

- Content source: `projects.json` (public README and dated GitHub Actions evidence).
- Build: `python scripts/build.py`.
- Check: `python scripts/build.py --check && python scripts/validate.py`.
- Deploy: GitHub Pages from `main:/docs`.
- Images: original branded project previews, plus matching portal, Haggle and Spoke cards. The optional image preparation script requires Pillow, Windows fonts and existing original source preview files; it is not required for site builds.

Project CI evidence is historical and does not establish live integration or production status. Keep evidence dates and limitations explicit.

The project source repositories retain their own licenses. NOKTO brand assets remain NOKTO identity assets.
