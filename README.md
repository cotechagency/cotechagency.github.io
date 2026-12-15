# Cotech Agency — Android Games

Official GitHub Pages website for Cotech Agency games.

## Important files

- `index.html` — homepage
- `app-ads.txt` — AdMob verification for all Cotech Agency games in the same AdMob account. Do not rename or move this file.
- `unpack-privacy.html` — Unpack the Impossible privacy policy
- `unpack-delete-account.html` — Unpack the Impossible account-deletion page
- `last-bridge.html` — Last Bridge game page
- `last-bridge-privacy.html` — Last Bridge privacy policy
- `last-bridge-terms.html` — Last Bridge terms
- `arrow-privacy.html` — Arrow Infinity privacy policy
- `assets/style.css` — shared website design
- `assets/script.js` — homepage animation and current year

Contact: cotechagency@gmail.com
- `assets/games/` — optimized feature graphics and icons for Tank Fighter, Unpack the Impossible, and Arrow Infinity. Last Bridge artwork can be added here later.
- The site supports dark and light mode; the visitor's choice is remembered in their browser.

## Adding a new game

**Start with `NEW-GAME-CHECKLIST.md`** — the full step-by-step for every new
game (website, Play Console, Play Games, AdMob, store listing, testing).
For the website part, one command does it all:

```
python tools/new-game.py --name "Game Name" --package com.cotechagency.gamename --description "One line about the game."
```

Manual alternative:

The hero has no games in it — it is studio branding only, so the number of games never affects it. The games grid below expands automatically: game cards wrap into new rows for 10, 20 or more games.

1. Put the new game's icon and feature graphic in `assets/games/` (WebP recommended).
2. Copy one `<article class="game-card">...</article>` block in the Games section, change the artwork, name, description, tags, and links.
3. Add its privacy page at the repo root and link it from the card and the support list.
