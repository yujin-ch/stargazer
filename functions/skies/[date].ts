/** GET /skies/YYYY-MM-DD : one past night. Tonight and future nights are refused, so nothing is given away. */
import PACKS from "../../cf/packs.gen.js";
import { pastDates, nightPage, type Pack } from "../../site/skies";

const packs: Record<string, string> = PACKS;

export async function onRequestGet({ params }: { params: { date?: string | string[] } }): Promise<Response> {
  const date = String(params.date ?? "");
  const dates = pastDates(Object.keys(packs)); // newest first
  const i = dates.indexOf(date);
  if (i < 0) {
    return new Response("Not found", { status: 404, headers: { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" } });
  }
  const pack = { date, ...JSON.parse(packs[date]) } as Pack;
  const html = nightPage(pack, dates[i + 1], dates[i - 1]);
  return new Response(html, { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "public, max-age=3600" } });
}
