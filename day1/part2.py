#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  2 14:54:35 2025

@author: katyhagerty
"""

import re

with open('input2.txt', 'r') as f:
    data = f.readlines()
    f.close()

# def zeros(direction, start_pt, mag):
#     if direction == 'L':
#         passes_zero = abs((start_pt - mag) // 100)
#     else:
#         passes_zero = abs((start_pt + mag) // 100)
        
#     if start_pt

def main(data):
    answer = 0
    start_pt = 50
    
    for i, line in enumerate(data):
        direction = re.search('\D', line).group(0)
        mag = int(re.search('\d+', line).group(0))
                
        remainder = mag % 100
        
        passes_zero = (start_pt + mag) // 100

        if direction == 'L':
            # if remainder != 0:
            # passes_zero = abs((start_pt - mag) // -100)
            # passes_zero = mag //-100
            start_pt -= remainder
        else:
            # if remainder != 0:
            # passes_zero = abs((start_pt + mag) // 100)
            start_pt += remainder
        
        
        # if remainder == 0:
            # passes_zero -= 1
                    
        # if start_pt < 0:
        #     start_pt += 100
        # elif start_pt > 99:
        #     start_pt -= 100

        start_pt = start_pt % 100            
        if start_pt == 0:
            answer += 1              
            passes_zero -= 1
        
        # if passes_zero > 0:
        answer += passes_zero
        # print(f'input: {line.strip()}')
        # print(f'start pt: {start_pt}')
        # print(f'passes: {passes_zero}')
        print(f'answer: {answer}')
        print('')
        
       
    return answer

if __name__ == '__main__':
    answer = main(data)