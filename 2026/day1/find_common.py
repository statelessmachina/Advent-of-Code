#!/usr/bin/env python3

import sys

def main(input_file, part2):

    with open(input_file, 'r') as file:

        answer = 1
        id_dict = dict()
        id_keys = list(id_dict)

        for line in file:
            id_number = int(line[:-1])

            if id_number in id_keys:
                id_dict[id_number] += 1

            else:
                id_dict[id_number] = 1
            
            id_keys = list(id_dict)
                
        if part2:
            highest3 = False

        else:
            highest3 = True

        sorted_id_list = sorted(id_dict, key=lambda member: id_dict[member], reverse=highest3)

        for id_num in sorted_id_list[:3]:
            answer *= id_num

        return answer


if __name__ == "__main__":
    part2 = True if len(sys.argv) > 2 and sys.argv[2] == "part2" else False
    print(main(sys.argv[1], part2))
