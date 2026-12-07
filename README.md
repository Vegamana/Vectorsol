# Vector Sol website (static)
Plain HTML/CSS/JS. No frameworks, no Firebase/Vercel, no paid services.
- Edit content in `build.py`, then `python3 build.py` regenerates the 4 pages (or edit the HTML directly).
- Screenshots: preview images load from `assets/screens/<slug>.jpg` first (boring-foods, startree-fractions, dispazio),
  then fall back to the free WordPress mShots service, then a styled placeholder.
  For best performance, capture real screenshots (1280x900) and save them to `assets/screens/` (see capture.sh).
- Contact form: no backend; it opens the visitor's email client prefilled.
