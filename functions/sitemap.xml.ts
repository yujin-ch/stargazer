/** GET /sitemap.xml : the static pages plus every archived (already finished) night. */
import PACKS from "../cf/packs.gen.js";
import { SITE } from "../site/chrome";
import { pastDates } from "../site/skies";

const STATIC = ["/", "/how-to-play", "/skies/", "/making-stargazer", "/about", "/contact", "/privacy", "/terms"];

export async function onRequestGet(): Promise<Response> {
  const nights = pastDates(Object.keys(PACKS as Record<string, string>));
  const urls = [
    ...STATIC.map((p) => `<url><loc>${SITE}${p}</loc></url>`),
    ...nights.map((d) => `<url><loc>${SITE}/skies/${d}</loc><lastmod>${d}</lastmod></url>`),
  ];
  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.join("\n")}\n</urlset>\n`;
  return new Response(xml, { headers: { "Content-Type": "application/xml; charset=utf-8", "Cache-Control": "public, max-age=3600" } });
}
