#!/usr/bin/env python3

import sys
from collections import deque

def is_overlapping(range1: range, range2: range) -> bool:
    '''
    Checks of 2 ranges overlap.
    '''
    if len(range1) == 0 or len(range2) == 0:
        return False
    start1, end1 = (min(range1), max(range1))
    start2, end2 = (min(range2), max(range2))
    return max(start1, start2) <= min(end1, end2)

def min_max(range1: range, range2: range) -> range:
    '''
    Returns range object starting at the min of 2 ranges
    and ending at the max of 2 ranges, inclusive (+1)
    '''
    start1, end1 = (min(range1), max(range1))
    start2, end2 = (min(range2), max(range2))
    return range(min(start1,start2), max(end1, end2)+1)

answer = 0
count_ranges = 0
if len(sys.argv) > 2:
    with open(sys.argv[1], 'r') as ranges, open(sys.argv[2], 'r') as ingredients:
        fresh_list = list()
        ingredient_list = list()
        for line in ranges:
            new_range = list(int(i.strip('\n')) for i in line.split("-"))
            new_range[1] = new_range[1] + 1
            fresh_list.append(range(*new_range))
            fresh_list = sorted(fresh_list, key= lambda x: x[0])

        for ingredient in ingredients:
            ingredient = int(ingredient.strip('\n'))
            for fresh_range in fresh_list:
                if ingredient in fresh_range:
                    answer += 1
                    break

        print(f"{answer=}")

else:
    with open(sys.argv[1], 'r') as ranges:
        fresh_queue = deque()
        for line in ranges:
            new_range = list(int(i.strip('\n')) for i in line.split("-"))
            fresh_queue.append(new_range)
            fresh_queue = deque(sorted(fresh_queue, key= lambda x: x[0]))

        print(f"{fresh_queue=}")

        current_range=list()
        while fresh_queue:
            



        #for num_range in final_ranges:
        #    answer += len(num_range)
        #    count_ranges += 1
        #    print(f"\n{num_range=}\n{answer=}\n{count_ranges=}")

        #print(answer)
        #print(f"\n{final_ranges=}")
