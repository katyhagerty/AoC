#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 20:48:26 2026

@author: katyhagerty
"""

import itertools
import re
from collections import deque

def read_input(path):
    with open(path, 'r') as file:
       inputs = file.readline()
    return inputs.split()

def find_no(button, no):
    if re.match('\[\d\]',button):
        number = re.search('\[(\d)\]', button).group(1)
        no = no + number
        
    elif re.match('\[\*\d\]', button):
        number = re.search('\[\*(\d)\]', button).group(1)
        no = str(int(no) * int(number))
        
    elif re.match('\[\/\d\]', button):
        number = re.search('\[\/(\d)\]', button).group(1)
        no = str(int(no) // int(number))
        
    elif re.match('\[\d\-\>\d\]', button):
        old = re.search('\[(\d)\-\>(\d)\]', button).group(1)
        new = re.search('\[(\d)\-\>(\d)\]', button).group(2)
        no = no.replace(old, new)
        
    elif re.match('\[oct\]',button):
        no = f'{int(no):o}'
        
    elif button == '[bksp]':
        if len(no) == 1:
            no = str(0)
        else:
            no = no[:-1]
            
    return no

def main(buttons):
    
    combos = itertools.product(buttons, repeat=3)
    
    all_no= []
    for combo in combos:
        no = '0'
        for button in combo:
            no = find_no(button,no)
                
        # print(f'{no}: {combo}')
        all_no.append(int(no))
        
    return set(all_no)


'''
def solve_backtracking(candidates):
    results = []
    path = []

    def backtrack(start_index):
        # 1. Base Case: Check if the current path is a complete solution
        if is_valid_solution(path):
            results.append(path[:])  # Append a shallow copy of path
            return

        # 2. Iterate through available choices
        for i in range(start_index, len(candidates)):
            # Optional Pruning: Skip invalid choices early
            if not is_valid_choice(candidates[i], path):
                continue

            # Choose: Add the candidate to the current path
            path.append(candidates[i])

            # Explore: Recurse to build the rest of the solution
            backtrack(i + 1)

            # Unchoose (Backtrack): Remove the candidate to try the next option
            path.pop()

    backtrack(0)
    return results

'''
    
def part2(buttons):
    
    sums = {'0'}
    candidates = deque(['0'])
    
    while candidates:
        i = candidates.popleft()
        for b in buttons:
            no = find_no(b, i)
            if len(no) <= 4 and no not in sums:
                candidates.append(no)
                sums.add(i)
    
    return sums


if __name__ == '__main__':
    buttons = read_input('day5_inputs.txt')
    # total = sum(main(buttons))
    # print(total)
    sums = part2(buttons)
    sums = [int(i) for i in sums]
    print(sum(set(sums)))
                
            