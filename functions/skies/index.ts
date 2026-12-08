/** GET /skies/ : the Past skies archive index (only nights already over everywhere). */
import PACKS from "../../cf/packs.gen.js";
import { pastDates, indexPage } from "../../site/skies";

const packs: Record<string, string> = PACKS;

export async function onRequestGet(): Promise<Response> {
  const dates = pastDates(Object.keys(packs));
  const counts: Record<string, number> = {};
  for (const d of dates) counts[d] = (JSON.parse(packs[d]).items ?? []).length;
  return new Response(indexPage(dates, counts), { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "public, max-age=600" } });
}
