cd ${SMERALDO:-.}/k
P=../v/bin/python
{ for t in uno doppio squadra; do echo "TT=$t $P tn3.py"; done; for c in no annulla occupato cade bye fuga quattro quattro_no squadra; do echo "CASO=$c $P tn4.py"; done; } | xargs -P 3 -I{} sh -c 'o=$(env {} 2>&1 | tail -4 | cut -c1-300); echo "== {}"; echo "$o"'
