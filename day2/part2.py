#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  3 16:09:49 2025

@author: katyhagerty
"""

import re

with open('test_input.txt', 'r') as f:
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
            for j in range(1, l//2 + 1):
                substring = str(i)[0:j]
                k = 0
                while substring == str(i)[j: j + len(substring) + 1]:
                    k += len(substring)
                    
                
                

                    
    return answer
    
if __name__ == '__main__':
    answer = main(data)