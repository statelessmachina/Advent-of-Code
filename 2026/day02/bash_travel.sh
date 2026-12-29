#!/usr/bin/env bash

#input_file=$(cat $1)

#if [[ $# -gt 1 && $2 -eq "part2" ]]; then
#
#else
#
#fi

distance=(r o y g b v)
distance_o=("${distance[@]:2:5}" "${distance[@]:0:2}")

declare -p distance
declare -p distance_o

distance_s=([0]="r" [1]="o" [2]="y" [3]="g" [4]="b" [5]="v")
distance_s=([0]="o" [1]="y" [2]="g" [3]="b" [4]="v" [5]="r")
distance_s=([0]="y" [1]="g" [2]="b" [3]="v" [4]="r" [5]="o")
distance_s=([0]="g" [1]="b" [2]="v" [3]="r" [4]="o" [5]="y")
distance_s=([0]="b" [1]="v" [2]="r" [3]="o" [4]="y" [5]="g")
distance_s=([0]="v" [1]="r" [2]="o" [3]="y" [4]="g" [5]="b")


for i in {0..5};do 
    distance_s=("${distance[@]:$i:6}" "${distance[@]:0:$i}")
    declare -p distance_s

done
