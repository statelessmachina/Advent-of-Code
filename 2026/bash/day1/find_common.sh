#!/usr/bin/env bash

input_file=$(cat $1)
id_num_arr=()
rev=()
max_prod=1

while read -r line;
do
    ((id_num_arr[$line]++))
done <<< "$input_file"

for key in "${!id_num_arr[@]}";do
    new_key=${id_num_arr[$key]}$key
    rev[$new_key]=$key
done

rev_keys=("${!rev[@]}")

if [[ $# -gt 1 && $2 -eq "part2" ]]; then
    for i in ${rev_keys[@]::3};do
        max_prod=$(($max_prod * rev[$i]))
    done

else
    for i in ${rev_keys[@]: -3};do
        max_prod=$(($max_prod * rev[$i]))
    done
fi


echo "$max_prod"

