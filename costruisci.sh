#!/bin/bash
# Ricostruisce la ROM e la pagina per il browser. Servono i file elencati nel README.
set -e
cd "$(dirname "$0")"; export SMERALDO="$PWD"; PY=${PY:-python3}
$PY slow.py                      # Smeraldo: lotte rapide, nuovi Pokémon, Regigigas  -> slow.gba
$PY elv.py slow.gba k/em.gba     # Electivire e Magmortar                          -> k/em.gba
cp "rom/Pokemon - Versione Rosso Fuoco (Italy).gba" k/fr.gba
(cd k && $PY build.py)           # Kanto, Settipelago, Deoxys, gioco online         -> k/uni.gba
if [ -f web/mgba.js ]; then (cd web && $PY mkh.py); else echo "Manca web/mgba.js: vedi README, la pagina non è stata creata."; fi
