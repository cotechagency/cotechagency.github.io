# New Game Launch Checklist — Cotech Agency

Use this for EVERY new game. Do the steps in order. Tick each box.
The golden rule: **one app-ads.txt for all games, separate privacy page per game.**

Game name: ____________________
Package: com.cotechagency.____________________
Slug (for URLs): ____________________  (example: parking-master)

---

## 0. Before anything — get these from the developer

- [ ] Final package name (lowercase only, never changes after first upload)
- [ ] Debug SHA-1 (from signingReport) — and release/upload SHA-1 when ready
- [ ] Does the game use: Play Games sign-in? Saved Games? Leaderboards? Achievements?
- [ ] Does the game use: rewarded ads? interstitial ads? banner? (banner: usually NO)
- [ ] Target audience (default for our games: 13+, not directed at children)
- [ ] Icon (512×512) + feature graphic (1024×500)

## 1. Website pages FIRST (so OAuth + Play Console links work)

Run the generator from the repo root:

```
python tools/new-game.py --name "Game Name" --package com.cotechagency.gamename --description "One line about the game."
```

It creates the game page, privacy page, terms page, homepage card, and legal links.

- [ ] Upload repo to GitHub, commit, wait 1–2 minutes
- [ ] Open and confirm all 3 links load:
  - https://cotechagency.github.io/<slug>.html
  - https://cotechagency.github.io/<slug>-privacy.html
  - https://cotechagency.github.io/<slug>-terms.html
- [ ] Check the privacy text matches the game (ads? sign-in? cloud save? purchases?)
      If the game has accounts/purchases/analytics, tell Muse — privacy text must change.

## 2. Play Console app

- [ ] All apps → Create app
- [ ] App name = game name, language English (United States) – en-US
- [ ] App or game: **Game** · Free or paid: **Free**
- [ ] Tick both declarations → Create app

## 3. Play Games Services (skip if game has no Play Games)

Do this early — Saved Games activation can take up to 24 hours.

- [ ] Grow users → Play Games Services → Setup and management → Configuration
- [ ] Create Play Games Services project → **Create a new Google Cloud project**
      (never reuse another game's project)
- [ ] Edit properties → **Saved Games ON** → Save (if game uses cloud save)
- [ ] Note the **Project ID** (this is the App ID for the developer)
- [ ] OAuth consent screen:
  - Audience: **External**
  - App name = game name (must match)
  - Support email + developer contact: cotechagency@gmail.com
  - Home page: https://cotechagency.github.io/<slug>.html
  - Privacy policy: https://cotechagency.github.io/<slug>-privacy.html
  - Terms: https://cotechagency.github.io/<slug>-terms.html
  - Scopes: `games`, `games_lite`, `drive.appdata` (drive.appdata only for Saved Games)
  - **Publish** the consent screen
- [ ] Credentials → Add credential → Android:
  - Package name = final package
  - SHA-1 = developer debug SHA-1 (add upload + Play app-signing SHA-1 later)
- [ ] Testers → add your own Google account (exact account used on the phone)
- [ ] Leaderboards / achievements: create only what developer asks, keep Draft
- [ ] **Do NOT publish** the Play Games project until developer puts IDs in code
      and phone testing passes (sign-in, score, cloud save)

## 4. AdMob (skip if game has no ads)

Same account for all games: **pub-1896591650615103**

- [ ] Create app in AdMob (Android), link it to the Play Console app when live
- [ ] Create ad units the developer asked for (usually rewarded + interstitial, no banner)
- [ ] Note: App ID, rewarded unit ID, interstitial unit ID
- [ ] app-ads.txt: **DO NOT add a new line.** The root file already has:
      `google.com, pub-1896591650615103, DIRECT, f08c47fec0942fa0`
      One line covers every game on this account. Only add a line if a game
      ever uses a DIFFERENT AdMob account.
- [ ] For verification: Play Console store Website must be under
      cotechagency.github.io, then AdMob → app-ads.txt → Check for updates.
      Crawl can take up to 24 hours. Don't panic before that.

## 5. Store listing + declarations

- [ ] Store settings → Website: https://cotechagency.github.io/<slug>.html
- [ ] Contact email: cotechagency@gmail.com
- [ ] Privacy policy URL: https://cotechagency.github.io/<slug>-privacy.html
- [ ] Ads declaration: Yes (if game has ads)
- [ ] Target audience: 13+ (unless game is truly for children — then stop, ask Muse)
- [ ] Data safety: match the privacy page (ads identifiers, Play Games ID, etc.)
- [ ] Content rating questionnaire
- [ ] Store listing: icon, feature graphic, screenshots, short + full description

## 6. Send IDs to developer — ONE message, all together

```
Game: <name>
Package: com.cotechagency.<...>
Play Games Project/App ID: <...>
Leaderboard ID(s): <...>
Achievement IDs: <...>
AdMob App ID: ca-app-pub-1896591650615103~<...>
Rewarded unit: ca-app-pub-1896591650615103/<...>
Interstitial unit: ca-app-pub-1896591650615103/<...>
Privacy: https://cotechagency.github.io/<slug>-privacy.html
```

## 7. Testing before publish

- [ ] Developer confirms IDs are in code
- [ ] Phone test: guest play works, sign-in works, cloud save works, ads load (test ads first)
- [ ] Never click your own live ads
- [ ] Only after tests pass: publish Play Games project + send release for review

## Common traps (we already hit these — don't repeat)

- ❌ Adding duplicate app-ads.txt lines per game → one line covers all
- ❌ Privacy page naming the wrong package → generator prevents this
- ❌ Publishing Play Games before phone test → sign-in breaks for players
- ❌ Reusing another game's Google Cloud project → always create new
- ❌ Capital letters in package name → lowercase only
- ❌ Tester account ≠ phone account → sign-in fails with no clear error
- ❌ Forgetting Saved Games 24h activation → turn it ON on day one
