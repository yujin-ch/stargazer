"""Write the static content pages (How to play, Making Stargazer, Contact) and keep the shared header and footer
of every static page in public/ in step with site/chrome.ts.   python3 scripts/site/pages.py"""
import re, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
chrome = open(os.path.join(ROOT, "site/chrome.ts")).read()
HEADER = re.search(r"export const HEADER = `(.*?)`;", chrome, re.S).group(1)
FOOTER = re.search(r"export const FOOTER = `(.*?)`;", chrome, re.S).group(1)
ADS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6290030781424085" crossorigin="anonymous"></script>'

def shell(title, desc, path, body):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title}</title>
<meta name="description" content="{desc}" />
<link rel="canonical" href="https://playstargazer.io{path}" />
<link rel="stylesheet" href="/pages.css" />
<link rel="icon" href="/logo.svg" type="image/svg+xml" />
<link rel="icon" href="/icons/favicon-32.png" sizes="32x32" type="image/png" />
<link rel="apple-touch-icon" href="/icons/apple-touch-icon.png" />
{ADS}
</head>
<body>
<main>
  {HEADER}
  <article class="card">
{body}
  </article>
  {FOOTER}
</main>
</body>
</html>
"""

PAGES = {}
PAGES["how-to-play"] = ("How to play Stargazer · rules, scoring and tips",
 "How to play Stargazer, the daily one-minute telescope game: the rules, the five kinds of find, scoring, combos, streaks, tips and answers to common questions.",
 """    <h1>How to play</h1>
    <p class="lead">One minute at the telescope. Name what drifts by.</p>

    <p>Stargazer is a daily picture-naming game. Every night there is one new sky, and everyone in the world gets the same one. When you press the button, the telescope opens and a clock starts at sixty seconds. One by one, objects drift into the eyepiece: a teapot, a capybara, a penny-farthing, a samovar. Your job is to recognise each one and type its name before the clock runs out. That's the whole game, and a run takes about a minute.</p>

    <h2>The basics</h2>
    <ul>
      <li><b>Type what you see.</b> You don't need to press Enter. As soon as a right answer is typed, it's accepted and the next object slides in.</li>
      <li><b>Everyday names count.</b> Each object has a list of accepted names, so "lightbulb", "light bulb" and "bulb" all work. Plurals and small spelling slips are fine too: if you're one letter off, the game asks "did you mean …?" and Enter takes it.</li>
      <li><b>Some answers are too vague.</b> If you type "boat" for a tugboat or "clock" for a cuckoo clock, the game asks "what kind?" so you can be more specific.</li>
      <li><b>Skip what you can't place.</b> Press Tab on a keyboard, or tap Skip. A skip costs two seconds, so it's better than staring.</li>
      <li><b>Answers give time back.</b> Every right answer adds a second or more to the clock, more for harder finds. A good run can last well past a minute.</li>
    </ul>

    <h2>The five kinds of find</h2>
    <p>Every object belongs to a difficulty band. Easy ones come first, and as you keep answering, the sky gets harder. A skip drops it back down a little, so the game keeps you near the edge of what you know.</p>
    <ul class="bands">
      <li style="--c:#dbe2ee"><i></i><b>Moon</b><br>everyday things · 10 points</li>
      <li style="--c:#2ce8f5"><i></i><b>Planet</b><br>a little trickier · 20 points</li>
      <li style="--c:#a8f08a"><i></i><b>Comet</b><br>takes a second look · 30 points</li>
      <li style="--c:#e07ab8"><i></i><b>Nebula</b><br>hard to place · 50 points</li>
      <li style="--c:#feae34"><i></i><b>Black Hole</b><br>very rare · 80 points</li>
      <li style="--c:#6e6890"><i></i><b>???</b><br>some nights, something else is out there</li>
    </ul>
    <p>Harder finds also start more zoomed in and more out of focus, then slowly pull back into view. That is where the zoom bonus comes in.</p>

    <h2>Scoring</h2>
    <ul>
      <li><b>Zoom bonus.</b> Name an object while the telescope is still pulling back and it's worth half again as much. Recognising a Nebula from a blurry close-up is worth 75 points instead of 50.</li>
      <li><b>Steady hand.</b> Answers in a row multiply your points: ×1.1 after three, ×1.25 after six and ×1.5 after ten. A skip resets the count.</li>
      <li><b>Clear the sky.</b> If you name everything before the clock runs out, every second left is worth five more points.</li>
    </ul>
    <p>When the run ends you see your observing log, with every find and skip, and a picture of your night drawn as a star dial. You can share that picture: it never gives away an answer.</p>

    <h2>Streaks and your universe</h2>
    <p>Play on consecutive nights to build a streak. Every object you name joins your universe, a slowly growing galaxy of everything you've ever spotted, sorted into eight houses such as creatures, food and plants, tools and craft, and music and art. Over time it shows what you're best at spotting. Your log lives in your own browser, and you can sign in if you'd like it to follow you to another device.</p>

    <h2>Tips</h2>
    <ul>
      <li>Type the first name that comes to mind. The common name is almost always accepted.</li>
      <li>Don't wait for a perfect view. The zoom bonus rewards a quick guess, and a wrong guess costs nothing.</li>
      <li>Skip early. Two seconds lost on a skip is cheaper than ten seconds of staring.</li>
      <li>Look at shape before detail. Through a blurry eyepiece, the outline of an object gives it away first.</li>
    </ul>

    <h2>Questions</h2>
    <dl>
      <dt>When does the new sky arrive?</dt><dd>At midnight in your own time zone. Everyone gets the same sky for their date.</dd>
      <dt>Can I play again?</dt><dd>Your first run of the night is the one that counts. You can replay any earlier night from Past skies in the Star Atlas, just for fun.</dd>
      <dt>How is "you outspotted X%" worked out?</dt><dd>Stargazer doesn't collect scores. Instead, every night a large crowd of simulated stargazers plays the exact same sky, each with their own eye and speed, and your score is placed among theirs.</dd>
      <dt>Can I see past skies?</dt><dd>Yes: <a href="/skies/">Past skies</a> lists every night that has finished everywhere in the world, with every object and a note about each.</dd>
      <dt>Is it free?</dt><dd>Yes. You don't need an account, and there is nothing to buy.</dd>
    </dl>
    <a class="play" href="/">LOOK THROUGH THE TELESCOPE</a>""")

PAGES["making-stargazer"] = ("Making Stargazer · how a night's sky is made",
 "A short devlog on how Stargazer is made: picking the objects, generating and hand-checking the pictures, sorting them by difficulty, and the pixel-art telescope around them.",
 """    <h1>Making Stargazer</h1>
    <p class="lead">How a night's sky gets made, honestly.</p>

    <p>Stargazer started as a simple question: what would a daily puzzle look like if it were about <i>seeing</i> rather than spelling? Word games test what you can produce. A picture game tests what you can recognise, and most of us can recognise far more than we could ever list. The telescope gave that idea a world: a dark hill, a brass eyepiece, and a sky full of things that shouldn't be there.</p>

    <h2>Choosing the objects</h2>
    <p>Every week starts with a list of about two hundred objects, twenty-nine for each night. They're chosen by hand. A good Stargazer object has to be nameable from its shape alone, it shouldn't need a brand name, and it should be something people around the world might know. We avoid repeats, so no object comes back once it has been in a sky.</p>
    <p>Each object gets a short list of accepted names. A French press is also a cafetière, a coffee press and a plunger. Some names are marked as too vague: "boat" won't do for a tugboat, so the game asks what kind. Each object also gets a one-line note with a small true fact, which you see in your observing log after a run. Writing those notes is one of the nicest parts of the job.</p>
    <p>Finally, every object is placed in a difficulty band, from Moon (a mug, a snowman) up to Black Hole (a praxinoscope, an olm). That is a judgement call. The question we ask is: how many people would name this within three seconds of seeing a clear picture of it?</p>

    <h2>The pictures</h2>
    <p>The pictures in Stargazer are generated with an AI image model. We tried drawing every object by hand in pixel art first, and the early nights of the game used those drawings. They were charming, but at the size of a telescope eyepiece many objects became guesswork, and a week of new skies was far more than one person could draw. Generated pictures let each object look like itself.</p>
    <p>We ask for nine objects at a time, laid out in a three-by-three grid on a flat green background, like a photo studio's green screen. A script cuts the sheet into nine pictures and removes the green. Objects that are themselves green, such as okra or a kakapo, are made on grey instead, so they don't disappear with the background.</p>
    <p>Then every picture is checked by a person. A review sheet puts each night's twenty-nine objects side by side, with the original picture, the cut-out and the most pixelated stage. We look for the wrong object, missing parts, wrong details, and anything that won't read through the eyepiece. Some fail. In one recent week, six out of two hundred and three were redone: a clear plastic protractor that vanished against the green, a rake and a radish whose green parts were cut away with the background, and an old brass horn that came out the wrong shape. Those were made again, twice each, and the better one kept.</p>

    <h2>Through the eyepiece</h2>
    <p>Each picture is turned into a short strip of stages, from a few large pixels to the full picture. In the game, an object starts zoomed in and blocky, then pulls back and sharpens. Harder bands start blurrier and further in. That reveal is what makes the zoom bonus work: the earlier you recognise something, the more of a guess it is.</p>
    <p>Everything around the pictures, the hill, the telescope, the brass rim and the star atlas, is drawn as pixel art in code. We keep it to a few simple rules: one pixel size per layer, no soft blurs, glows built from patterns of dots, and animation that moves in small steps. It is meant to feel like an old game you half remember.</p>

    <h2>The crowd on the hill</h2>
    <p>At the end of a run, Stargazer tells you how you did against everyone else. We decided early not to collect players' scores. Instead, the game runs a crowd of simulated stargazers through the same sky, each with a different eye and speed, and places your score among theirs. It is a model, and we tune it: in December we found it had been too generous, because the simulated players weren't getting the bonus seconds that real players earn, so they scored too low. That is fixed now.</p>

    <h2>Small and independent</h2>
    <p>Stargazer is made by a very small team. There's no app to install and no account required. If you spot a mistake in a picture, a missing name, or an object that was far too hard for its band, we really want to know. Write to <a href="mailto:hello@playstargazer.io">hello@playstargazer.io</a>.</p>
    <a class="play" href="/">LOOK THROUGH THE TELESCOPE</a>""")

PAGES["contact"] = ("Contact · Stargazer",
 "How to reach the people who make Stargazer: report a wrong picture or a missing answer, suggest an object, or ask a question.",
 """    <h1>Contact</h1>
    <p class="lead">We read everything.</p>
    <p>Stargazer is made by a small independent team. The best way to reach us is by email:</p>
    <p class="mail"><a href="mailto:hello@playstargazer.io">hello@playstargazer.io</a></p>

    <h2>Good things to write about</h2>
    <ul>
      <li><b>A wrong or confusing picture.</b> Tell us the date and what you saw. If a picture doesn't match its name, we'll fix it.</li>
      <li><b>An answer that should have counted.</b> Many objects have several names around the world. Tell us what you typed and we'll add it if it's right.</li>
      <li><b>An object idea.</b> We're always looking for things that are fun to recognise.</li>
      <li><b>Something broken.</b> Let us know your device and browser and what happened.</li>
      <li><b>Your account or data.</b> To delete a cloud save, you can do it yourself in the game's account panel, or write to us. See the <a href="/privacy">privacy page</a> for what we keep.</li>
      <li><b>Community skies.</b> To report a player-made sky, use the report button in the game, or write to us with its link. See the <a href="/terms">community rules</a>.</li>
    </ul>
    <p>We usually reply within a few days.</p>
    <a class="play" href="/">LOOK THROUGH THE TELESCOPE</a>""")

for slug, (title, desc, body) in PAGES.items():
    open(os.path.join(ROOT, f"public/{slug}.html"), "w").write(shell(title, desc, f"/{slug}", body))

# keep header + footer (and the ad loader) of the hand-written static pages in step
for f in ("about", "privacy", "terms"):
    p = os.path.join(ROOT, f"public/{f}.html")
    s = open(p).read()
    s = re.sub(r'<div class="top">.*?</div>', lambda m: HEADER, s, count=1, flags=re.S)
    s = re.sub(r"<footer>.*?</footer>", lambda m: FOOTER, s, count=1, flags=re.S)
    if "adsbygoogle.js" not in s:
        s = s.replace("</head>", ADS + "\n</head>", 1)
    open(p, "w").write(s)
print("pages written")
