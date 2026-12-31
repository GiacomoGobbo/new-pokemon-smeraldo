# New Pokemon Smeraldo

An unofficial, fan-made mod of Pokémon Emerald (Italian version), built for personal use.
It joins Hoenn, Kanto and the Sevii Islands into one game and adds online play for up to four friends, right in the browser.

![Three players in the same online lobby](docs/lobby.png)

> **This repository contains code only**, plus the few screenshots on this page. It includes no ROMs, save files, sprite files or
> ready-to-play game: you need your own copies of the original games. Pokémon is a trademark of Nintendo, Creatures and
> GAME FREAK, which are not affiliated with this project.

The game itself, and the web page around it, are in Italian.

## Features

### One game, two regions and the Sevii Islands

- Kanto and the Sevii Islands are reachable from Hoenn, with raised levels
- Fly works across regions: press SELECT on the map to switch, then pick any place you have already visited
- The PokéNav shows the map and title of the region you are in

### New Pokémon and events

- Magnezone, Dusknoir, Electivire and Magmortar; Pokémon that used to evolve by trading now evolve by level
- Red dots on the PokéNav map mark trainers who want a rematch
- Regigigas, a post-game battle that only starts with Regirock, Regice and Registeel in your party
- A story episode about the origins of Deoxys

### Online with friends

- Lobbies for up to 4 players, joined with a six-letter code
- See each other on the map, and talk through voice chat
- A small region map over the game shows where everyone in the lobby is; tap it for names and places (browser version)
- Battles: 1 vs 1, doubles, 2 vs 1, 2 vs 2, or teaming up against two trainers
- Walking in line as a pair? Trainers who want a double battle now fight both of you together
- Hunt together: one player leads through the tall grass, the others follow in line and join the battle
- If a direct connection between two networks fails, the lobby falls back to an encrypted relay, voice included

### Faster to play

- Shorter battle transitions and move animations, and quicker saving
- x2 and x3 speed; in a lobby, the host sets it for everyone
- Touch controls on phones, keyboard or gamepad on computers

## Screenshots

| Following the leader | Hunting together |
|:---:|:---:|
| ![Four players walking in line through tall grass](docs/follow-the-leader.png) | ![Two players fighting two wild Pokémon](docs/co-op-hunt.png) |
| **Regigigas** | **Kanto on the PokéNav** |
| ![A wild Regigigas appears](docs/regigigas.png) | ![The map of Kanto on the PokéNav](docs/kanto-map.png) |

| Choosing what to do with a friend | On a phone |
|:---:|:---:|
| <img src="docs/online-menu.png" alt="The online menu with all battle modes" width="480"> | <img src="docs/phone.png" alt="The game on a phone with touch controls" width="240"> |

## Project layout

| Path | Contents |
|---|---|
| `mkpatch.py`, `build.py`, `slow.py`, `elv.py` | changes to Emerald |
| `k/build.py`, `k/world.py`, `k/stanze.py`, `k/volo.py`, `k/fly.c` | merging Kanto and the Sevii Islands, and flying between regions |
| `k/dlc.py`, `k/dlc.c`, `k/dlc_art.py` | Deoxys episode |
| `k/net.c`, `k/net.py` | online play inside the ROM |
| `k/mappe.py`, `k/rivincite.c` | places on the region maps: rematch dots and online map |
| `k/salva.py` | fast saving and battle fixes |
| `web/pagina.html`, `web/w.c`, `web/mk.sh`, `web/mkh.py` | browser page |
| `amici.lua` | online play with mGBA on a computer |
| `k/do.py`, `k/tut.py`, `k/tn*.py`, `k/nav.py`, `k/cop.py`, `k/rg.py`, `web/*.js` | automated tests |

Code comments and most file names are in Italian.

## Building

You need to supply these files yourself (git ignores them):

- `rom/Pokemon - Versione Smeraldo (Italy).gba`
- `rom/Pokemon - Versione Rosso Fuoco (Italy).gba`
- `sym/pokeemerald.sym`: symbols from the [pokeemerald](https://github.com/pret/pokeemerald) project, `symbols` branch
- `sprite/`: PNG files named `mz`, `rg`, `dk` (front), with the suffixes `s` = shiny, `b` = back, `bs` = shiny back;
  `ev_f`, `ev_fs`, `ev_b`, `ev_bs` for Electivire, and the same names starting with `mm_` for Magmortar

Tools: Python 3 with `keystone-engine`, `capstone`, `pillow` and `numpy`, plus `arm-none-eabi-gcc`.

The browser page also needs the [mGBA](https://github.com/mgba-emu/mgba) 0.10.2 sources in `web/src/mgba-0.10.2`,
compiled with Emscripten through `web/mk.sh`, and PeerJS (`npm install peerjs` inside `web/pj`).

```bash
./costruisci.sh
```

This produces `k/uni.gba` and `web/New Pokemon Smeraldo Online.html`. Both contain data from the original games: **do not publish them**.

## Tests

These are the scripts used during development. They also need a library built from mGBA (`emu.c`) and save files that are
not included, so they will not run as they are.
