#!/bin/bash
# tutte.sh: genera gli stati della Bocca (espressione x apertura) e le mani
P=1400; i=0; go(){ OMP_NUM_THREADS=1 ./maschera $P 2 $2 $3 $4 /tmp/mk-$1.raw; }
export -f go; export P
{ for m in 0 .1 .2 .3 .42 .55 .7 .85 1; do echo "0_${m} $m .15 0"; done; for m in 0 .3 .55 .7 .85; do echo "1_${m} $m .95 .75"; done; for m in 0 .2 .4 .6 .8; do echo "2_${m} $m -.7 .45"; done; for m in 0 .15 .4 .7 1; do echo "3_${m} $m 1 0"; done; } | xargs -P 2 -L 1 bash -c 'go $0 $1 $2 $3'
