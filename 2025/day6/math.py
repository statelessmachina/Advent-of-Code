#!/usr/bin/env python3

import sys
import re
from math import prod

def collapse_list(iterable: list[int]) -> int:
    if iterable[-1] == '*':
        return prod(iterable[:-1])
    else:
        return sum(iterable[:-1])

def main(input_file, part2):
    answer = 0

    with open(input_file, 'r') as input:
        if part2:

            input_array = list(line.replace('\n',' ') for line in input)
            temp_operators = re.findall(r'[^ ]{1}\s+', input_array[-1])
            operators = list()
            for i in range(len(temp_operators)-1):
                operators.append(temp_operators[i][:-1])
            operators.append(temp_operators[-1])
            print(f"{input_array=}\n{operators=}")
            for col in operators:
                print(f"{col} {len(col)}")

            #for line in input_array:
            #    print(line)

            #print(*operators, sep='')
            
            return answer
        
        else:
            input_array = list(line.replace('\n','').split() for line in input)
            number_array = list(list(map(int, row)) for row in input_array[:-1])
            number_array.append(input_array[-1])
            print(f"{input_array=}\n{number_array=}")

            input_array = list(zip(*number_array))
            
            number_array = list()
            for line in input_array:
                number_array.append(collapse_list(line))

            number_array.append('+')

            return collapse_list(number_array)
        

if __name__ == "__main__":
    part2 = True if len(sys.argv) > 2 and sys.argv[2] == "part2" else False
    #print(main(sys.argv[1], part2))
    main(sys.argv[1], part2)
