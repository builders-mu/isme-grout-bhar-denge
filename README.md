# Isme Grout Bhar Denge

A meme game made by Builders.mu. The wall keeps scrolling down with holes in it. You fill them with grout before they cross the leak line, while snakes roll across, Hakla Shahrukh crawls in for boss fights and Puneet Superstar floats past screaming.

The whole game is one file, `index.html`. Art, sounds and code are all inside it, so there's nothing to install or build.

## How to play

Tap a hole and Grout bhai throws grout into it. Bigger holes show x2, x3 or x4 and need more than one throw.

Don't hit a rolling snake with your grout. It bites, and Grout bhai loses health.

Grab the grout bag when it pops up. If your grout runs out, Arpit walks in, says "hum pe to hai hi na", and the game is over.

You also lose if too many holes cross the hazard line (5 on Normal), or if your health runs out.

Health doesn't come back on its own. Tap the glass of ganne ka juice when it shows up to heal.

## Levels and bosses

Levels 1 to 5 need 7, 9, 11, 13 and 15 holes. After that the target grows by 6 holes each level, and the wall and snakes keep getting faster.

After every 5th level (5, 10, 15 and so on) comes a boss fight with Hakla Shahrukh. He crawls around the wall cracking it and shoots little Hakla heads at you. He stays until you beat him. From level 15 he turns red, grows horns, gets bigger and screams higher.

Beating him pays a big pile of BIMAL.

## Powers

You carry up to 3 powers. Each one charges on its own, and every new game starts with them full.

| Power | Unlocks | What it does |
|---|---|---|
| Sheru Bhai | From the start | Three dhops, then he throws grout everywhere, filling holes and squashing snakes |
| Desi Batman | Reach level 5 | Rides in on a buffalo that fills holes with upla and runs over snakes |
| Shonivar | Reach level 10 | Grout bhai lies down on a charpai under a shield, with unlimited grout, while BIMAL falls from the sky |

Each power lasts as long as its song. You can change the order of your 3 slots in Shop, under Powers.

## BIMAL and the shop

BIMAL is the in-game money. You earn it by clearing levels, popping Puneet Superstar, beating Hakla, catching falling BIMAL, and from your score at game over. A new high score adds a bonus.

You can spend it in the shop:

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

At game over, tap Share. The game makes a 1080 x 1920 picture of your result, sized for an Instagram story or reel. On phones that support it, Share opens the share sheet directly. Save image downloads it, and long-pressing the picture works everywhere.

## Controls

| Action | Touch | Keyboard |
|---|---|---|
| Throw grout | Tap the wall | Click |
| Use a power | Tap its button, bottom left | 1, 2, 3 |
| Pause | Pause button, top left | P or Esc |

Settings let you turn music and sound effects on or off, and pick Easy (7 leaks), Normal (5) or Hard (1).

## Deploy on Vercel

1. Put `index.html`, `vercel.json` and this README at the root of a GitHub repo.
2. On vercel.com, choose Add New, then Project, and import the repo.
3. Set Framework Preset to Other and leave the build settings empty.
4. Press Deploy.

Every push to the repo redeploys automatically.

## Run it locally

Open `index.html` in any modern browser. To test it the way a website runs it, use:

```
npx serve .
```

## Technical notes

Everything is plain HTML, CSS and JavaScript with no frameworks. Sounds play through the Web Audio API, and the background music is generated in code. Progress (BIMAL, karnis, unlocked powers, best score) is saved in the player's own browser through localStorage, so clearing site data resets it. Fonts load from Google Fonts. Without internet the game still works, with plain fonts.

## Credits

Made by the Builders.mu team at Masters' Union.

The meme clips and photos belong to their original creators and are used here for parody and fun. Pan masala branding in the game is a parody (BIMAL) and isn't connected to any real brand.
