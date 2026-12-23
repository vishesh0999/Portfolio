# The walk

Source of the 3D portfolio at `/new/`.

- `src/scene.js`: the 3D world. `src/main.js`: scrolling, reading view, menu. `src/tools.js`: the small tools on study pages.
- `gen/content.py`: every word on the home page and the teardowns. Edit text here.
- `studies/`: the five case studies with code and results. Study pages are built from these files.
- `src/data.json`: the study records behind each group of dots.

## Build

```bash
npm install
pip install markdown
npm run build        # writes ../public/new
```

Pushing to `main` puts it live. `src/reflector.js` comes from three.js (MIT). Fonts: Cabinet Grotesk and General Sans by Indian Type Foundry.
