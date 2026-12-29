#!/usr/bin/env python3

import sys

def get_distance(sequence_list, in_dict, in_start):
    distance = 0
    distance_dict = in_dict
    start = in_start
    for station in sequence_list:
        distance += distance_dict[start][station]
        start = station
    
    return distance

def get_sorted_sequence(in_sequence, in_dict):
    return sorted(in_sequence, key=lambda station: in_dict[station], reverse=True)

def main(input_file, part2):
    # hard codes distances to each station from each starting point
    # with a dictionary of dicionaries
    distance_dict = {
    'r': {'o':1, 'y':2, 'g':3, 'b':4, 'v':5, 'r':6},
    'o': {'y':1, 'g':2, 'b':3, 'v':4, 'r':5, 'o':6},
    'y': {'g':1, 'b':2, 'v':3, 'r':4, 'o':5, 'y':6},
    'g': {'b':1, 'v':2, 'r':3, 'o':4, 'y':5, 'g':6},
    'b': {'v':1, 'r':2, 'o':3, 'y':4, 'g':5, 'b':6},
    'v': {'r':1, 'o':2, 'y':3, 'g':4, 'b':5, 'v':6}
    }
    start = 'r'
    
    with open(input_file, 'r') as file:
        for line in file:
            if part2:
                final_sequence = get_sorted_sequence(line[:-1], distance_dict[start])

            else:
                final_sequence = line[:-1]

    return get_distance(final_sequence, distance_dict, start)

if __name__ == "__main__":
    part2 = True if len(sys.argv) > 2 and sys.argv[2] == "part2" else False
    print(main(sys.argv[1], part2))

# Initially I thought I needed to reorder the input sequence continuously as each 
# subsequent maximal station is found. However, this  is not necessary. To find 
# the furthest station from any given station the priority order will always be 
# itself then the reverse order of the stations.
# e.g. if starting at 'r', you should look for all 'r's in the sequence. Once all 
# 'r's have been exhausted, the next station should be chosen in reverse order 
# according to 'r's distance dict (distance_dict[r]={'o':1, 'y':2, 'g':3, 'b':4, 'v':5, 'r':6})
# The optimal priority ordering to find the max distance from any starting point 
# will always be the reverse of the station order 'roygbv' -> 'vbgyor' making 
# sure to shift the stations to the left (or right) until the starting station 
# is at the front. e.g. since starting at 'r', shift 'vbgyor' to the right to get
# 'rvbgyo'. This is now the priority order for each sequence starting at 'r'.
# This optimal priority order turns out to be the starting station's distance_dict.
