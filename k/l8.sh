cd ${SMERALDO:-.}/k; export ROM=k/uni_n.gba TM=570 MAXF=300000
SEME=61 N=3 V=7 SQ=3,2,5 LV=10,14 RIT=20 ../v/bin/python do.py > ds_61.txt 2>&1 &
SEME=71 N=3 V=7 SQ=1,3,4 LV=10,14 RIT=8 ../v/bin/python do.py > ds_71.txt 2>&1 &
RUG=46 LVJ=10,10,12,12 SEME=101 N=4 V=6 SQ=2,2,2,2 RIT=12 ../v/bin/python do.py > ds_101.txt 2>&1 &
(RUG=46 LVJ=10,14 SEME=102 N=2 V=1 SQ=4,4 RIT=10 TM=280 ../v/bin/python do.py > ds_102.txt 2>&1;SEME=103 N=3 V=7 SQ=2,3,6 LV=20,24 RIT=30 TM=280 ../v/bin/python do.py > ds_103.txt 2>&1) & wait
for q in 61 71 101 102 103; do grep -h "SEME\|Error\|ORDINE" ds_$q.txt|cut -c1-220; done
