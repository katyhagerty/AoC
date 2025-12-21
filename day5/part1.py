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
    
    # id_ranges = list()
    # for r in ranges:
    #     lb, ub = [int(i) for i in r.split('-')]
    #     # id_ranges = id_ranges.union(range(lb, ub + 1))
    #     id_ranges.append(range(lb, ub + 1))
    
        
    for i in ids:
        for r in ranges:
            lb, ub = [int(i) for i in r.split('-')]
            if lb <= i <= ub:                    
                answer += 1
                break
            
    return answer    
    
if __name__ == '__main__':
    answer = main(data)