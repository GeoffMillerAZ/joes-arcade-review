# Joe's arcade review

Live review: https://geoffmilleraz.github.io/joes-arcade-review/

Two base reviews cover the PDF-derived control panel and an automated compatible cabinet mockup. A third, independently skippable quality-controls demo adds candidate hardware, purchase links and a review-only DXF without changing the base files or CAM. We can make any modifications needed. All hardware and fabrication choices require confirmation. These are review CAD files, not qualified ShopSabre machine programs.

Download each standalone HTML for offline3D, or its complete ZIP. Base bundles include PDF/STEP/DXF/parameters; the optional controls ZIP includes shopping notes, dimensions and review-only DXF, with no machine motion. The HTML needs no server, CDN or account. Downloaded copies keep working after hosting is removed. Public repositories and their history may be copied by others, so removing a link cannot retract copies.

This repo contains only an audited review distribution with clean history. The private engineering workspace retains sources, generation, full CAD/browser/PDF checks and CAM qualification work. No garage photos or private build records are included.

## Local publication

Python3 and Go Task are required for `task check`, which audits this exact distribution and archive contents. Full regeneration, validation and `task deploy` run in the private engineering workspace before publication. This public repo has no deployment task that can bypass those checks.

GitHub Pages publishes `live` at its root. There is no custom CI workflow or DNS. GitHub runs its built-in Pages publication after push. To remove hosting, disable Pages in repository settings. Keep local downloads first.
