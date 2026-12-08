/**
 * The shared header, footer and page shell for Stargazer's plain pages (About, How to play, Past skies...).
 * Static pages in public/ carry a copy of the same header and footer (scripts/site/sync-chrome.py keeps them in step);
 * Pages Functions (the Past skies archive, the sitemap) import it from here.
 */
export const SITE = "https://playstargazer.io";

export const HEADER = `<div class="top"><a class="home" href="/"><img class="mark" src="/logo.svg" width="24" height="24" alt="" />STARGAZER</a><nav><a href="/how-to-play">How to play</a><a href="/skies/">Past skies</a><a href="/about">About</a><a href="/contact">Contact</a></nav></div>`;

export const FOOTER = `<footer><a href="/">Play</a> · <a href="/how-to-play">How to play</a> · <a href="/skies/">Past skies</a> · <a href="/making-stargazer">Making Stargazer</a> · <a href="/about">About</a> · <a href="/privacy">Privacy</a> · <a href="/terms">Community rules</a> · <a href="/contact">Contact</a></footer>`;

export const esc = (s: string) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]!);

/** A full page in the same look as the static pages. */
export function page(o: { title: string; description: string; path: string; body: string }): string {
  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>${esc(o.title)}</title>
<meta name="description" content="${esc(o.description)}" />
<link rel="canonical" href="${SITE}${o.path}" />
<link rel="stylesheet" href="/pages.css" />
<link rel="icon" href="/logo.svg" type="image/svg+xml" />
<link rel="icon" href="/icons/favicon-32.png" sizes="32x32" type="image/png" />
<link rel="apple-touch-icon" href="/icons/apple-touch-icon.png" />
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6290030781424085" crossorigin="anonymous"></script>
</head>
<body>
<main>
  ${HEADER}
  <article class="card">
${o.body}
  </article>
  ${FOOTER}
</main>
</body>
</html>`;
}
