#!/usr/bin/env bash

input_file=$(cat $1)
id_num_arr=()
rev=()
max_prod=1

# read in file data
# counts each id as each line is read in
# to avoid iterating multiple times over same data
while read -r line;
do
    ((id_num_arr[$line]++)) 
done <<< "$input_file"

# since bash auto sorts associative arrays by key
# we create an array where the key is the count 
# concatenated with the id. This way, the array is 
# sorted by the count without losing the ids that have
# the same count. 
# e.g. if id 354 and 543 both have a count of 5 they will 
# be created in rev as rev[5354]=354 and rev[5543]=543, 
# thus sorting them by the count '5' but one doesn't 
# overwrite the other when added to the array since this
# creates unique keys for each
# acknowledged: this only works if all ids have the same
# number of digits. If id digits vary, additional logic
# should be added to normalize id length.
for key in "${!id_num_arr[@]}";do
    new_key=${id_num_arr[$key]}$key
    rev[$new_key]=$key
done

# Create an array with only the keys to allow for creating a
# slice ("subarray") of the first or last 3. Saves times on the 
# for loop since it only loops over 3 ids instead of all of them.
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

