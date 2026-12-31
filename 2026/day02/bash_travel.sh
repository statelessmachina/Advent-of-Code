#!/usr/bin/env bash

input_file=$(cat $1)

start="r"
distance=0

declare -A distance_r=([y]="2" [v]="5" [r]="6" [o]="1" [g]="3" [b]="4")
declare -A distance_o=([y]="1" [v]="4" [r]="5" [o]="6" [g]="2" [b]="3")
declare -A distance_y=([y]="6" [v]="3" [r]="4" [o]="5" [g]="1" [b]="2")
declare -A distance_g=([y]="5" [v]="2" [r]="3" [o]="4" [g]="6" [b]="1")
declare -A distance_b=([y]="4" [v]="1" [r]="2" [o]="3" [g]="5" [b]="6")
declare -A distance_v=([y]="3" [v]="6" [r]="1" [o]="2" [g]="4" [b]="5")

declare -A distance_rev=([r]="1" [v]="2" [b]="3" [g]="4" [y]="5" [o]="6")

get_distance(){
    for station in ${station_arr[@]};do
        case "$start" in
            r) 
            add_distance="${distance_r[$station]}"
            ;;
            
            o) 
            add_distance="${distance_o[$station]}"
            ;;

            y) 
            add_distance="${distance_y[$station]}"
            ;;

            g) 
            add_distance="${distance_g[$station]}"
            ;;

            b) 
            add_distance="${distance_b[$station]}"
            ;;

            v) 
            add_distance="${distance_v[$station]}"
            ;;
        esac
        distance=$((distance + add_distance))
        start=$station
    done
    
}

while read -r read_sequence;do
    seq_length=${#read_sequence}
    station_arr=()

    for ((i=0; i < seq_length; i++));do
        station_arr[i]="${read_sequence:i:1}"
    done
done <<< "$input_file"

if [[ $# -gt 1 && $2 -eq "part2" ]]; then
    rev=()
    for key in "${!station_arr[@]}";do
        station="${station_arr[$key]}"
        r_distance="${distance_rev[$station]}"
        key=$(printf "%.6d" ${key})
        new_key="$r_distance$key"
        rev[$new_key]="$station"
    done

    station_arr=("${rev[@]}")
    get_distance

else
    get_distance
fi
echo "${distance}"
