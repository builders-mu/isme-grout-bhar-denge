# Isme Grout Bhar Denge

A meme game made by Builders.mu. The wall keeps scrolling down with holes in it. You fill them with grout before they cross the leak line, while snakes roll across, Puneet Superstar floats past screaming, and bosses show up: Hakla Shah Rukh and Ravi Kishan.

The game you play is one file, `index.html`. Every image, sound and line of code is inside it, so there is nothing to install or build to run it.

## How to play

Tap a hole and Grout bhai throws grout into it. Bigger holes show x2, x3 or x4 and need more than one throw.

Don't hit a rolling snake with your grout. It bites, and Grout bhai loses health.

Grab the grout bag when it pops up. If your grout runs out, Arpit walks in, says "hum pe to hai hi na", and the game is over.

You also lose if too many holes cross the hazard line (5 on Normal), or if your health runs out. Health doesn't come back on its own. Tap the glass of ganne ka juice when it shows up to heal. When health drops below half, Grout bhai asks for it: "juice pila do".

## Levels, unlocks and bosses

| Level | What happens |
|---|---|
| 2 | Puneet Superstar floats in for the first time. Hit him 10 to 15 times and he bursts into BIMAL |
| 3 | Desi Batman power unlocks |
| 5 | Hakla Shah Rukh boss. He crawls, cracks the wall and spits little Hakla heads at you |
| 7 | Shonivar power unlocks |
| 10 | Hakla Shah Rukh again, two of them, stronger |
| 15 | Ravi Kishan boss. He dances, dodges your throws, stomps cracks into the wall and shouts sound waves at you |
| 20 and later | Hakla turns evil (red, horns, bigger, higher voice) and keeps getting stronger. Ravi returns every 15 levels |

Bosses stay until you beat them, and each one pays a big pile of BIMAL.

## Powers

You carry up to 3 powers. Each one charges on its own, and every new game starts with them full.

| Power | Unlocks | What it does |
|---|---|---|
| Sheru Bhai | From the start | Three dhops, then he throws grout everywhere, filling holes and squashing snakes |
| Desi Batman | Level 3 | Rides in on a buffalo that fills holes with upla and runs over snakes |
| Shonivar | Level 7 | Grout bhai lies down on a charpai under a shield, with unlimited grout, while BIMAL falls from the sky |

In normal levels, Sheru and Batman take over and you can't throw while they run. In boss fights you can keep throwing, the power starts instantly, and its song plays only briefly so the boss music stays on top. Powers hit Hakla for reduced damage and never hit Ravi; against Ravi they only fill his cracks. Shonivar's shield blocks boss attacks. You can change the order of your 3 slots in Shop, under Powers.

## BIMAL and the shop

BIMAL is the in-game money. The counter at the top right shows what you've earned this run, and every big reward flies into it as a "+N" popup. You earn it by clearing levels, popping Puneet Superstar, beating bosses, catching falling BIMAL, and from your score at game over. A new high score adds a bonus.

| Item | Price (BIMAL) |
|---|---|
| Lal Karni | 2,000 |
| Kaali Karni | 6,000 |
| Chrome Karni | 20,000 |
| Sone ki Karni | 75,000 |
| Heere ki Karni | 2,50,000 |
| +25 health | 800, 2,500, 6,000, 15,000, 40,000 |

Better karnis throw faster, hold more grout, and fill more of a hole in one throw. The top tiers also splash nearby holes.

## Sharing your score

At game over, tap Share. The game makes a 1080 x 1920 picture of your result, sized for an Instagram story or reel. On phones that support it, Share opens the share sheet. Save image downloads it, and long-pressing the picture works everywhere.

## Controls

| Action | Touch | Keyboard |
|---|---|---|
| Throw grout | Tap the wall | Click |
| Use a power | Tap its button, bottom left | 1, 2, 3 |
| Pause | Pause button, top left | P or Esc |

Settings let you turn music and sound effects on or off, and pick Easy (7 leaks), Normal (5) or Hard (1).

## Test links

Add one of these to the end of the game's address to jump straight into a fight. Each works once, then the game goes back to normal.

| Add this | You get |
|---|---|
| `#ravi` | Ravi Kishan boss |
| `#hakla-5` | First Hakla Shah Rukh |
| `#hakla-10` | Second Hakla, two of him |
| `#hakla-20` | Evil Hakla |

To remove them before launch, delete the line in `source/template.html` that starts with `const hm=location.hash.match`, together with the `if(S.test)` lines right after it, then rebuild.

## Repo layout

```
index.html            the built game (this is what Vercel serves)
vercel.json           Vercel settings
.vercelignore         keeps source/ off the live site
source/
  template.html       game code, with %%PLACEHOLDERS%% where assets go
  build.py            embeds every asset into the template and writes ../index.html
  assets/images/      character cutouts (.webp)
  assets/audio/       trimmed meme clips (.mp3)
```

## Editing the game

1. Change `source/template.html`, or replace a file in `source/assets/` and keep the same name.
2. From the `source` folder, run `python3 build.py`. It writes a fresh `index.html` at the repo root.
3. Commit and push. Vercel redeploys on its own.

Values you can tweak sit near the top of the script, under `TWEAKABLE CONFIG`:

| Setting | Default | Meaning |
|---|---|---|
| `UNLOCKS.desiBatman` | 3 | Level that unlocks Desi Batman |
| `UNLOCKS.shahRukh` | 5 | First Hakla fight, then every multiple of this |
| `UNLOCKS.shoniwar` | 7 | Level that unlocks Shonivar |
| `UNLOCKS.raviBoss` | 15 | Ravi fight, then every multiple of this |
| `RAVI.hp` | 60 | Ravi's health |
| `RAVI.dodge` / `RAVI.dodgeMin` | 0.45 / 0.12 | Dodge chance at full and near-zero health |
| `RAVI.crackMin` / `RAVI.crackMax` | 3.5 / 6 | Seconds between stomps |
| `RAVI.atkMin` / `RAVI.atkMax` | 6 / 9 | Seconds between voice attacks |
| `RAVI.atkDmg` | 14 | Damage per sound wave |
| `RAVI.reward` | 1500 | BIMAL for beating Ravi |
| `RAVI_LINES` | 5 lines | Start time and length of each Ravi dialogue in `s_rkatk.mp3` |
| `POWER_BOSS_DMG` / `POWER_BOSS_CAP` | 0.3 / 0.25 | Power damage on Hakla, and the most one power use can take off |

## Deploy on Vercel

1. Push this folder to a GitHub repo, with `index.html` at the repo root.
2. On vercel.com, choose Add New, then Project, and import the repo.
3. Set Framework Preset to Other and leave the build settings empty.
4. Press Deploy.

Every push to the repo redeploys automatically.

## Run it locally

Open `index.html` in any modern browser. To test it the way a website runs it, run `npx serve .` in the repo folder.

## Technical notes

Plain HTML, CSS and JavaScript with no frameworks and no server code. Sounds play through the Web Audio API and unlock on the first tap, as mobile browsers require. The background music is generated in code. Progress (BIMAL, karnis, unlocked powers, best score) is saved in each player's own browser through localStorage, so clearing site data resets it. Fonts load from Google Fonts; without internet the game still works with plain fonts.

## Credits

Made by the Builders.mu team at Masters' Union.

The meme clips and photos belong to their original creators and are used here for parody and fun. The pan masala in the game is a parody brand (BIMAL) and isn't connected to any real company.
