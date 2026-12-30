#!/usr/bin/env bash

input_file=$(cat $1)

distance=0

distance_v=([y]="3" [v]="6" [r]="1" [o]="2" [g]="4" [b]="5")
distance_r=([y]="2" [v]="5" [r]="6" [o]="1" [g]="3" [b]="4")
distance_o=([y]="1" [v]="4" [r]="5" [o]="6" [g]="2" [b]="3")
distance_y=([y]="6" [v]="3" [r]="4" [o]="5" [g]="1" [b]="2")
distance_g=([y]="5" [v]="2" [r]="3" [o]="4" [g]="6" [b]="1")
distance_b=([y]="4" [v]="1" [r]="2" [o]="3" [g]="5" [b]="6")

start=r

while read -r read_sequence;do
    seq_length=${#read_sequence}
    if [[ $# -gt 1 && $2 -eq "part2" ]]; then
        true
        
    else
        echo "${input_file}"
        for ((i=0; i < seq_length; i++));do
            station="${read_sequence:i:1}"
            add_dist=0
            case $station in
                "r")
                    add_dist="${distance_r[$station]}"
                ;;

                "o")
                    add_dist="${distance_o[$station]}"
                ;;

                "y")
                    add_dist="${distance_y[$station]}"
                ;;

                "g")
                    add_dist="${distance_g[$station]}"
                ;;

                "b")
                    add_dist="${distance_b[$station]}"
                ;;

                "v")
                    add_dist="${distance_v[$station]}"
                ;;

                *)
                    true
                ;;
            esac

            distance=$((distance + $add_dist))
            echo "${distance}"
        done
    fi
done <<< "$input_file"

#echo "${distance}"
