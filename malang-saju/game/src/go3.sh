cd /home/claude/hq
one(){ g=$1;P=$2;N=$3;L=$(python3 -c "print(','.join(str(i) for i in range($P) if i%26!=13))");W=$(python3 -c "print(','.join(str(13+26*k) for k in range($N)))");T=$(python3 -c "print($P-$P//26+$N)")
for t in 1 2 3 4;do [ $(ls f_$g 2>/dev/null|wc -l) -ge $T ] && break;python3 scene3.py --g $g --s 16 --p 67 --o f_$g --f $L;python3 scene3.py --g $g --s 20 --p 100 --o f_$g --f $W;done;echo DONE $g; }
one tteok 52 8; one hug 52 8; one gwiin 78 12
