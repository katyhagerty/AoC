#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  9 19:01:20 2025

@author: katyhagerty
"""

import numpy as np
import pandas as pd

with open('test_input.txt', 'r') as f:
    # data = f.readlines()
    data = f.read().splitlines()
    f.close()

# def right_to_left(line):
    # for num in line:
        

def make_lists(i):
    return list(i)
    
def main(data):
    answer = 0
    
    for i, line in enumerate(data):
        data[i] = line.strip().split()
    
    data_array = np.array(data)
    
    for line in data_array.T:
        operator = line[-1]
        
        df = pd.DataFrame(line)
        
        df = df.apply(make_lists)
        
        # new_no = right_to_left(line[:-1])        
        
        if operator == '+':
            answer += sum([int(i) for i in line[:-1]])
        else:
            answer += np.prod([int(i) for i in line[:-1]])
            
    return answer
    
    
if __name__ == '__main__':
    answer = main(data)