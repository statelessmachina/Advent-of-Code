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

def get_sorted_sequence(in_sequence, in_dict, in_start):
    return sorted(in_sequence, key=lambda next_station: in_dict[in_start][next_station], reverse=True)

def main(input_file, part2):
    distance_dict = {
    'r': {'o':1, 'y':2, 'g':3, 'b':4, 'v':5, 'r':6},
    'o': {'y':1, 'g':2, 'b':3, 'v':4, 'r':5, 'o':6},
    'y': {'g':1, 'b':2, 'v':3, 'r':4, 'o':5, 'y':6},
    'g': {'b':1, 'v':2, 'r':3, 'o':4, 'y':5, 'g':6},
    'b': {'v':1, 'r':2, 'o':3, 'y':4, 'g':5, 'b':6},
    'v': {'r':1, 'o':2, 'y':3, 'g':4, 'b':5, 'v':6},
    }
    start = 'r'
    
    with open(input_file, 'r') as file:
        for line in file:
            if part2:
                length_line = len(line)-1
                line = list(line[:-1])
                i = 0
                while i < length_line:
                    line = line[:i] + get_sorted_sequence(line[i:], distance_dict, start)
                    start = line[i]
                    i += 1
                    print(line)
                distance = get_distance(line, distance_dict, start)
                    

            else:
                distance = get_distance(line[:-1], distance_dict, start)

    return distance

if __name__ == "__main__":
    part2 = True if len(sys.argv) > 2 and sys.argv[2] == "part2" else False
    print(main(sys.argv[1], part2))
