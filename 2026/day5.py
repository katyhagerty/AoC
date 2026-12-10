#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 20:48:26 2026

@author: katyhagerty
"""

import itertools
import re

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
    
def part2(buttons):
    
    # def check(i):
    #     if len(i) > 4:
    #         return True
        
    #     else:
    #         check(i)
    
    all_no = list(main(buttons))
    for i in range(0,10000):
        if i not in all_no:
            for button in buttons:
                new_no = find_no(button, str(i))
                if len(new_no) <= 4 and new_no not in all_no: 
                    all_no.append(new_no)
                    
    return sum([int(i) for i in all_no])

if __name__ == '__main__':
    buttons = read_input('day5_inputs.txt')
    # total = sum(main(buttons))
    # print(total)
    print(part2(buttons))
                
            