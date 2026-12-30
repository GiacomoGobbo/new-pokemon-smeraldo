# New Pokemon Smeraldo

Modifica amatoriale e non ufficiale di Pokémon Smeraldo (versione italiana), fatta per uso personale.
Unisce Hoenn, Kanto e il Settipelago e aggiunge il gioco online tra amici.

**Qui c'è solo il codice.** La repository non contiene ROM, salvataggi, sprite né il gioco pronto:
servono le proprie copie dei giochi. Pokémon è un marchio di Nintendo, Creatures e GAME FREAK, che non hanno
alcun legame con questo progetto.

## Cosa fa

- Lotte più rapide e salvataggio veloce
- Magnezone, Dusknoir, Electivire, Magmortar, evento di Regigigas
- Kanto e Settipelago con livelli rialzati e volo in entrambe le regioni
- Episodio di Deoxys
- Gioco online fino a 4 giocatori: ci si vede sulla mappa, sfide 1 contro 1, in doppio, 2 contro 1, 2 contro 2, caccia nell’erba alta con un capogruppo e gli altri in fila
- Pagina unica per il browser con lobby a codice, chat vocale e velocità x2/x3 decisa da chi crea la lobby

## File

| Percorso | Contenuto |
|---|---|
| `mkpatch.py`, `build.py`, `slow.py`, `elv.py` | modifiche a Smeraldo |
| `k/build.py`, `k/world.py`, `k/stanze.py`, `k/volo.py` | unione con Kanto e Settipelago |
| `k/dlc.py`, `k/dlc.c`, `k/dlc_art.py` | episodio di Deoxys |
| `k/net.c`, `k/net.py` | gioco online dentro la ROM |
| `k/salva.py` | salvataggio rapido e correzioni alle lotte |
| `web/pagina.html`, `web/w.c`, `web/mk.sh`, `web/mkh.py` | pagina per il browser |
| `amici.lua` | gioco online con mGBA per computer |
| `k/do.py`, `k/tn*.py`, `k/bl.py`, `web/*.js` | prove automatiche |

## Costruire il gioco

File da procurarsi (ignorati da git):

- `rom/Pokemon - Versione Smeraldo (Italy).gba`
- `rom/Pokemon - Versione Rosso Fuoco (Italy).gba`
- `sym/pokeemerald.sym`: i simboli del progetto [pokeemerald](https://github.com/pret/pokeemerald), ramo `symbols`
- `sprite/`: PNG chiamati `mz`, `rg`, `dk` (fronte), con `s` = cromatico, `b` = spalle, `bs` = spalle cromatico;
  `ev_f`, `ev_fs`, `ev_b`, `ev_bs` ed equivalenti `mm_` per Electivire e Magmortar

Programmi: Python 3 con `keystone-engine`, `capstone`, `pillow`, `numpy`, e `arm-none-eabi-gcc`.

Per la pagina servono anche i sorgenti di [mGBA](https://github.com/mgba-emu/mgba) 0.10.2 in `web/src/mgba-0.10.2`,
compilati con Emscripten tramite `web/mk.sh`, e PeerJS (`npm install peerjs` dentro `web/pj`).

```bash
./costruisci.sh
```

Si ottengono `k/uni.gba` e `web/New Pokemon Smeraldo Online.html`. Contengono dati dei giochi originali: **non vanno pubblicati**.

## Prove automatiche

Sono gli script usati durante lo sviluppo. Richiedono anche una libreria ricavata da mGBA (`emu.c`) e dei salvataggi,
non inclusi; non sono pronte all'uso così come sono.
