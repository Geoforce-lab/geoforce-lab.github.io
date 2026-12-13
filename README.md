# GEOFORCE — single-page academic website

A single static `index.html` with Latin Modern typography, white background, restrained Northwestern purple accents, and a sticky navigation menu linking to sections. No framework, database, build process, News page, or paid hosting is required. The concise homepage research description, group member profiles, publications (including both December 2026 arXiv preprints), photo captions and recruitment requirements are carried over from the latest supplied website. The group identity is the main heading; the PI's full profile and portrait are in the Group section, and contact details are at the bottom. The separate Research section has been removed.

## Update your current folder

1. Back up the existing website, especially the `assets/` directory.
2. Replace `index.html`, `style.css`, and `photos.js` with the new files. Keep every existing image in `assets/`. The `assets/README.txt` in this ZIP is only a reminder; it is not an image directory replacement.
3. The former separate `research.html`, `people.html`, `publications.html`, `photos.html`, `join.html`, and `news.html` are no longer needed. Remove them after checking the new page (including from GitHub, if already uploaded).
4. Open `index.html` locally, then check each navigation link, portrait and gallery image. Direct section links use `#home`, `#group`, `#publications`, `#photos`, `#join`, and `#contact`.

## Publish for free with GitHub Pages

Create or use a GitHub account/organization, then create a public repository named `OWNER.github.io` (replace OWNER with the actual username). Upload the files at the repository root, including `.nojekyll` and your existing assets directory. In Settings → Pages choose Deploy from a branch → main → / (root). Visit `https://OWNER.github.io` once deployed. See https://docs.github.com/en/pages/quickstart.

## Maintain the website

All content is now in `index.html`. Find the appropriate section by its ID. Add a paper by copying a `<li>` in the relevant year, a person by copying a `<article class="member">`, or a group photograph by copying a `<figure>` within the photo gallery. Update the `data-photo`, `href`, alt text, caption and date for new gallery photos. The JavaScript also automatically sets the full-size image link to the loaded image path. `style.css` handles typography and layout; `photos.js` handles local images and current-section navigation. Plain section links still work without JavaScript.

## Photographs

Keep your current `assets/` folder. Portrait filenames are unchanged:

| Person | Filename |
|---|---|
| Federico Ciardo | `federico.jpg` |
| Samuel Chen | `samuel.jpg` |
| Ari Silver | `ari.jpg` |
| Zekang Gong | `zekang.jpg` |
| Anubhav Roy | `anubhav.jpg` |
| Willa Cates | `willa.jpg` |
| Gabi Jamieson | `gabi.jpg` |

Group photographs: `agu26.jpg`, `qualifying.jpg`, `hike.jpg`, `farewell.jpg`, `farewell-2.jpg`, `group.jpg`. All paths are relative to `assets/`. Real images were not supplied with the website upload, so no photographs are included in this ZIP. Existing placeholders remain when images are missing. Portraits have a 4:5 crop and the gallery preserves the full image inside each frame.

Before cancelling Wix, recover any missing originals via Wix Media Manager or run the optional `python3 migrate_photos.py` (it skips existing files). The AGU26 photo should be added manually. Review permissions for group photographs, especially of former interns. Retain the old site until the new one and all images are verified. Update faculty/profile links to the new address before the old domain expires.

## Typography and verification

Latin Modern webfonts are requested from the same pinned public CDN as the previous site, with installed font and Georgia fallbacks. The fonts are not bundled. The new page works locally and on static hosting. Verify inherited factual details, affiliation, bibliography, external links and photos before publication. This revision preserves the user-supplied content and does not independently verify it. Design direction: a single-page academic site, inspired by the user's description of Northwestern's SOIL group website; its homepage could not be retrieved for a direct visual comparison.
