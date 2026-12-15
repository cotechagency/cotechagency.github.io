#!/usr/bin/env python3
"""Add a new Cotech Agency game to the website in one command.

Run from the repo root:
  python tools/new-game.py --name "Parking Master" --package com.cotechagency.parkingmaster --description "A parking and driving puzzle game."

Creates <slug>.html, <slug>-privacy.html, <slug>-terms.html in the site
theme, adds a homepage game card and legal links. Refuses to overwrite
existing pages. Does NOT touch app-ads.txt (one line covers all games).
"""
import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
import argparse
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EMAIL = "cotechagency@gmail.com"


def slugify(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if not slug:
        sys.exit("Could not make a slug from that name.")
    return slug


def page(title: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Cotech Agency</title>
<meta name="theme-color" content="#f7f8fa">
<link rel="icon" href="assets/cotech-logo.svg" type="image/svg+xml">
<script>(function(){{var t='light';try{{t=localStorage.getItem('cotech-theme')||'light';}}catch(e){{}}if(t!=='dark')t='light';document.documentElement.dataset.theme=t;}})();</script>
  <link rel="stylesheet" href="assets/style.css">
</head>
<body class="legal">
  <header class="site-header"><div class="site-header-inner">
    <a class="brand" href="./"><img class="brand-logo" src="assets/cotech-logo.svg" alt="Cotech Agency logo"></a>
    <nav class="nav" aria-label="Main navigation"><a href="./#games">Games</a><a href="./#legal">Privacy</a><button class="theme-toggle" type="button" data-theme-toggle onclick="window.cotechToggleTheme&&window.cotechToggleTheme()" aria-label="Switch color theme">🌙 Dark</button>
      <a class="nav-cta" href="mailto:{EMAIL}">Contact</a></nav>
  </div></header>
  <main class="legal-shell">
    <a class="back-link" href="./">← Back to Cotech Agency</a>
    <article class="legal-card">

{body}

    </article>
  </main>
  <footer class="site-footer"><div class="wrap footer-row"><div><img class="footer-logo" src="assets/cotech-logo.svg" alt="Cotech Agency logo"><strong>Cotech Agency</strong><br>Android games crafted in India.</div><div class="footer-links"><a href="./#games">Games</a><a href="./#legal">Privacy</a><a href="mailto:{EMAIL}">Contact</a></div></div></footer>
<script src="assets/script.js" defer></script>
</body>
</html>
"""


def main() -> None:
    ap = argparse.ArgumentParser(description="Add a new game to the Cotech Agency website.")
    ap.add_argument("--name", required=True, help='Game name, e.g. "Parking Master"')
    ap.add_argument("--package", required=True, help="Final package, e.g. com.cotechagency.parkingmaster")
    ap.add_argument("--description", default="", help="One line about the game")
    ap.add_argument("--slug", default="", help="URL slug (default: from name)")
    ap.add_argument("--emoji", default="🎮", help="Placeholder card emoji until artwork arrives")
    args = ap.parse_args()

    name = args.name.strip()
    package = args.package.strip()
    slug = args.slug.strip() or slugify(name)
    desc = args.description.strip() or f"{name} is an Android game by Cotech Agency."
    today = date.today().strftime("%d %B %Y")

    if package != package.lower():
        sys.exit("Package must be lowercase only.")
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        sys.exit("Slug may only contain lowercase letters, numbers and hyphens.")

    files = {
        f"{slug}.html": page(name, f"""<h1>{name}</h1>
<p>{desc} Play as a guest, or optionally sign in with Google Play Games for cloud save.</p>
<p><a href="{slug}-privacy.html">Privacy Policy</a> · <a href="{slug}-terms.html">Terms of Service</a></p>
<p>Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>"""),
        f"{slug}-privacy.html": page(f"{name} Privacy Policy", f"""<h1>{name} Privacy Policy</h1><p>Last updated: {today}</p>
<p>{name} (package <code>{package}</code>) is provided by Cotech Agency. The game is intended for users aged 13 and above and is not directed at children under 13.</p>
<h2>Guest play and local progress</h2><p>You can play as a guest without signing in. Game progress and settings are stored on your device.</p>
<h2>Google Play Games</h2><p>Sign-in with Google Play Games is optional. If you sign in, Google may provide your Play Games player name and player ID so the game can identify your player profile. If cloud save is used, your game progress is stored in Google Play Games Saved Games under your Google account. We do not receive your Google password.</p>
<h2>Advertising</h2><p>The game shows rewarded and interstitial advertisements through Google AdMob. Ads are requested as non-personalized and limited to a PG maximum ad content rating. AdMob and its partners may collect or share device or other identifiers, app interactions, diagnostics, and approximate location derived from IP address for advertising, analytics, fraud prevention, and ad delivery, subject to Google's policies.</p>
<h2>Internet use</h2><p>Internet access is used for advertisements, optional Google Play Games sign-in, and optional cloud save.</p>
<h2>Data deletion and sign-out</h2><p>You can sign out of Google Play Games in the game. Play Games data can also be managed or deleted through your Google account and Google Play Games controls. Local progress can be removed by clearing the app's storage or uninstalling the game. For privacy questions or deletion help, contact <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Changes</h2><p>We may update this policy when game features or services change. The updated version will be posted on this page.</p>
<p>Contact: Cotech Agency, <a href="mailto:{EMAIL}">{EMAIL}</a></p>"""),
        f"{slug}-terms.html": page(f"{name} Terms of Service", f"""<h1>{name} Terms of Service</h1><p>Last updated: {today}</p>
<p>By playing {name}, provided by Cotech Agency, you agree to these terms. The game is intended for users aged 13 and above.</p>
<h2>Use of the game</h2><p>You may play the game for personal, non-commercial entertainment. Do not cheat, exploit bugs, interfere with advertisements or online services, or attempt to access another player's account or save data.</p>
<h2>Accounts and cloud save</h2><p>Guest play is available. Optional Google Play Games sign-in and cloud save are provided through Google services and are subject to Google's terms. Keep your Google account secure. We cannot guarantee that cloud saves will always be available.</p>
<h2>Advertisements and rewards</h2><p>The game may show rewarded and interstitial advertisements. In-game coins and rewards have no cash value and may be changed, limited, or removed to keep the game fair and working.</p>
<h2>Availability</h2><p>The game is provided as available. Features may change or stop working because of updates, device differences, network problems, or third-party service changes.</p>
<h2>Contact</h2><p>Questions: <a href="mailto:{EMAIL}">{EMAIL}</a></p>"""),
    }

    for fname in files:
        if (ROOT / fname).exists():
            sys.exit(f"{fname} already exists — refusing to overwrite. Nothing changed.")
    for fname, content in files.items():
        (ROOT / fname).write_text(content)
        print(f"created {fname}")

    index = ROOT / "index.html"
    s = index.read_text()
    if f"<h3>{name}</h3>" not in s:
        card = f'''
        <article class="game-card bridge reveal">
          <div class="game-media bridge-media"><div><b>{name}</b><span>Coming soon</span></div></div>
          <div class="game-body">
          <div class="game-top">
            <div class="game-icon placeholder" aria-hidden="true">{args.emoji}</div>
            <span class="badge soon">Coming soon</span>
          </div>
          <h3>{name}</h3>
          <p>{desc}</p>
          <div class="tags"><span class="tag">Android</span><span class="tag">Play Games</span></div>
          <div class="card-links">
            <a href="{slug}.html">Game page</a>
            <a href="{slug}-privacy.html">Privacy</a>
            <a href="{slug}-terms.html">Terms</a>
          </div>
          </div>
        </article>
'''
        marker = '      </div>\n    </section>\n\n    <section class="section" id="support">'
        if marker not in s:
            sys.exit("Homepage games section marker not found — pages created, card NOT added.")
        s = s.replace(marker, card + marker, 1)
        print("homepage card added")
    if f'href="{slug}-privacy.html">{name}' not in s:
        legal = (f'            <a href="{slug}-privacy.html">{name} <span>Privacy →</span></a>\n'
                 f'            <a href="{slug}-terms.html">{name} <span>Terms →</span></a>\n')
        s = s.replace('          </div>\n        </div>\n\n        <div class="panel contact-card reveal">',
                      legal + '          </div>\n        </div>\n\n        <div class="panel contact-card reveal">', 1)
        print("legal links added")
    index.write_text(s)

    print(f"""
Done. After uploading to GitHub and waiting 1-2 minutes, these links work:
  Home:    https://cotechagency.github.io/{slug}.html
  Privacy: https://cotechagency.github.io/{slug}-privacy.html
  Terms:   https://cotechagency.github.io/{slug}-terms.html

app-ads.txt was NOT changed — the existing single line covers this game too.
Next: follow NEW-GAME-CHECKLIST.md from step 2.
If this game has accounts, purchases or analytics, privacy text must be updated first.""")


if __name__ == "__main__":
    main()
