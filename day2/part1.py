#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  3 16:09:49 2025

@author: katyhagerty
"""

import re

with open('input.txt', 'r') as f:
    data = f.read()
    data = data.split(',')
    f.close()
    
def main(data):
    answer = 0
    for line in data:
        lb, ub = line.split('-')
        lb = int(lb)
        ub = int(ub)
        for i in range(lb, ub + 1):
            l = len(str(i))
            if l % 2 == 0:
                first_half = str(i)[0:l//2]
                last_half = str(i)[l//2::]
                if first_half == last_half:
                    answer += i
                    
    return answer
    
if __name__ == '__main__':
    answer = main(data)