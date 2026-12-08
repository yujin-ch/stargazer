/**
 * The Past skies archive: which nights may be shown, and their pages.
 * A night is shown only once it is over everywhere on Earth (the last time zone is UTC-12), so the archive can never
 * give away tonight's sky or a future one.
 */
import { page, esc } from "./chrome";

export interface PackItem { id: string; img: string; band: number; names: string[]; note?: string }
export interface Pack { date: string; theme?: string; bands?: number; items: PackItem[] }

/** The first nightly sky the game served publicly. */
export const FIRST_NIGHT = "2026-11-26";

/** The latest date that is already over everywhere on Earth: yesterday in the last time zone (UTC-12). */
export function lastFinishedDate(now = Date.now()): string {
  const d = new Date(now - 12 * 3600 * 1000);
  d.setUTCDate(d.getUTCDate() - 1);
  return d.toISOString().slice(0, 10);
}

/** The archived dates, newest first. */
export function pastDates(all: string[], now = Date.now()): string[] {
  const last = lastFinishedDate(now);
  return all.filter((d) => d >= FIRST_NIGHT && d <= last).sort().reverse();
}

// Pack bands 1..6. The sixth stays a secret, as it is in the game.
const BANDS = [
  { name: "Moon", c: "#dbe2ee", blurb: "everyday things" },
  { name: "Planet", c: "#2ce8f5", blurb: "a little trickier" },
  { name: "Comet", c: "#a8f08a", blurb: "takes a second look" },
  { name: "Nebula", c: "#e07ab8", blurb: "hard to place" },
  { name: "Black Hole", c: "#feae34", blurb: "very rare" },
  { name: "???", c: "#6e6890", blurb: "something else" },
];

/** Old packs used 4 bands (Moon, Planet, Nebula, Black Hole); newer ones 5 or 6. */
function bandIndex(p: Pack, b: number): number {
  return (p.bands ?? 4) >= 5 ? Math.min(5, Math.max(0, b - 1)) : [0, 1, 3, 4][Math.min(3, Math.max(0, b - 1))];
}

export const longDate = (d: string) =>
  new Date(`${d}T12:00:00Z`).toLocaleDateString("en-GB", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });

export function indexPage(dates: string[], counts: Record<string, number>): string {
  const rows = dates.map((d) => `<li><a href="/skies/${d}">${esc(longDate(d))}</a> <span class="dim">· ${counts[d] ?? 0} finds</span></li>`).join("\n");
  return page({
    title: "Past skies · Stargazer",
    description: "Every past night of Stargazer, the daily one-minute telescope game: what drifted past the eyepiece each night, with a note on each find.",
    path: "/skies/",
    body: `    <h1>Past skies</h1>
    <p class="lead">Every night Stargazer shows one sky, the same for everyone. Here are the nights that are over, with every object that drifted past the eyepiece.</p>
    <p>Each page lists the night's finds from the easiest to the hardest, with the names the game accepts and a short note about each one. Tonight's sky is never shown here: a night only joins the archive once it has ended in every time zone on Earth. You can still play any past sky from the Star Atlas in the game.</p>
    <ul class="skies">
${rows}
    </ul>
    <a class="play" href="/">LOOK THROUGH THE TELESCOPE</a>`,
  });
}

export function nightPage(p: Pack, prev?: string, next?: string): string {
  const groups = new Map<number, PackItem[]>();
  for (const it of p.items) { const b = bandIndex(p, it.band); groups.set(b, [...(groups.get(b) ?? []), it]); }
  const sections = [...groups.keys()].sort((a, b) => a - b).map((b) => {
    const band = BANDS[b];
    const cards = groups.get(b)!.map((it) => {
      const name = it.names[0] ?? it.id;
      const also = it.names.slice(1).filter((n) => !n.startsWith("?"));
      return `      <li class="find" style="--c:${band.c}">
        <img src="/days/${p.date}/${esc(it.img)}.hi.webp" alt="${esc(name)}" width="224" height="224" loading="lazy" />
        <div><b>${esc(name[0].toUpperCase() + name.slice(1))}</b>
        ${also.length ? `<br><span class="dim">also accepted: ${esc(also.join(", "))}</span>` : ""}
        ${it.note ? `<p>${esc(it.note)}</p>` : ""}</div>
      </li>`;
    }).join("\n");
    return `    <h2 style="color:${band.c}">${esc(band.name)} <span class="dim">· ${band.blurb}</span></h2>
    <ul class="finds">
${cards}
    </ul>`;
  }).join("\n");
  const nav = `<p class="nightnav">${prev ? `<a href="/skies/${prev}">← ${esc(longDate(prev))}</a>` : "<span></span>"}<a href="/skies/">All past skies</a>${next ? `<a href="/skies/${next}">${esc(longDate(next))} →</a>` : "<span></span>"}</p>`;
  return page({
    title: `Stargazer sky for ${longDate(p.date)}`,
    description: `The ${p.items.length} objects in Stargazer's sky for ${longDate(p.date)}, from Moon to Black Hole, with the accepted names and a note on each.`,
    path: `/skies/${p.date}`,
    body: `    <h1>${esc(longDate(p.date))}</h1>
    <p class="lead">${p.items.length} objects drifted past the telescope this night.</p>
    ${nav}
${sections}
    ${nav}
    <a class="play" href="/">PLAY TONIGHT'S SKY</a>`,
  });
}
