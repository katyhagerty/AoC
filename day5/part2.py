#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec  7 16:01:04 2025

@author: katyhagerty
"""

with open('input.txt', 'r') as f:
    # data = f.readlines()
    data = f.read().splitlines()
    f.close()
    
def main(data):
    answer = 0
    sep = data.index('')
    ranges = data[:sep]
    ids = [int(i) for i in data[sep + 1:]]
           
    for i, r in enumerate(ranges):
        lb, ub = [int(i) for i in r.split('-')]
        ranges[i] = [lb, ub]

    ranges.sort()

    new_ranges = []
    for i in range(0, len(ranges)):
                
        right_lb, right_ub = ranges[i]
        # right_lb, right_ub = [int(i) for i in right.split('-')]
        new_ranges.append([right_lb, right_ub])
        
        if len(new_ranges) >= 2:
            left_lb, left_ub = new_ranges[-2]
            
            # ranges overlap
            if left_ub >= right_lb:
                new_ranges.pop()
                new_ranges[-1] = [left_lb, max(right_ub, left_ub)]
    
    for i in new_ranges:
        lb, ub = i
        answer += ub - lb + 1
            
    return answer
    
if __name__ == '__main__':
    answer = main(data)