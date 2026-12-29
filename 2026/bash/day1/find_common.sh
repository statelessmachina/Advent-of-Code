#!/usr/bin/env bash

input_file=$(cat $1)
id_num_arr=()
rev=()
max_prod=1

#main () {
#    
#
#}

if [[ $# -gt 0 ]]; then
    while read -r line;
    do
        ((id_num_arr[$line]++))
    done <<< "$input_file"
    
    for key in "${!id_num_arr[@]}";do
        new_key=${id_num_arr[$key]}$key
        rev[$new_key]=$key
    done

    rev_keys=("${!rev[@]}")
    
    for i in ${rev_keys[@]: -3};do
        echo "${rev[$i]}"
        max_prod=$(($max_prod * rev[$i]))
    done
    
    echo "$max_prod"

fi
