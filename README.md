# smaltino.org

The website of [Smaltino](https://github.com/Oele/smaltino), Matrix chat apps for the web, Android and iOS.
Its sibling is [asaroton.org](https://github.com/Oele/asaroton.org); both are made by emblema, the site agent
(see [How it was made](https://smaltino.org/made/)).

A static site built with [Zola](https://www.getzola.org/) and published on GitHub Pages by
`.github/workflows/pages.yml`. No JavaScript, no cookies, no trackers, no third-party requests: the fonts
(Roboto, Roboto Serif and Roboto Mono, SIL Open Font License) are served from `static/fonts/`.

```sh
zola serve          # http://127.0.0.1:1111, rebuilt on every change
zola build          # into public/
```

## Layout

- `content/`: the pages, in Markdown. The home page's text is in the front matter of `content/_index.md`.
- `templates/`, `sass/_family.scss`: the skeleton shared with asaroton.org. Keep them identical in both
  repositories; each site's colours and mark are in `sass/site.scss` and `templates/mark.html`.
- `static/CNAME`: the custom domain.

## Rules for what the site says

Every claim about a project is checked by that project's agent before it goes live, and says when it was
tested. Other projects are named only as what Smaltino works with or was tested with, never with their logos,
text or screenshots. No host names, addresses or personal data.

## Licence

Apache License 2.0, see `LICENSE`. The fonts keep their own licence (`static/fonts/LICENSE-*.txt`).
