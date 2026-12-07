#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Dec  5 21:11:01 2026

@author: katyhagerty
"""
import re

def read_input(path):
    with open(path, 'r') as file:
       inputs = file.readlines()
    return [i.strip() for i in inputs]

def read_input_part2(path):
    with open(path, 'r') as file:
        inputs = file.read()
    return inputs

def valid_sub(rel_ind,n):
    sub = ['?'] * n
    for letter, ind in set(rel_ind):
        if sub[ind] == '?':
            sub[ind] = letter
        else:
            return False
    return True

def main(line):
    total = 0
        
    # if '?' in line:
        
    if set(line) == {'?'}:
        return 1
    
    letters_ind = [[i.group(), i.start()] for i in re.finditer('\w', line)]
    
    unique_letters = set(re.findall('\w', line))
    
    for n in range(len(unique_letters), len(line) + 1):
        sub = ['?'] * n
        
        # Index of letter when line is split into substrings of len n
        rel_ind = [(i[0], i[1] % n) for i in letters_ind]
        
        # return n
        if valid_sub(rel_ind, n):
            return n             
    
    else:
        total += len(line)
                
    return total


if __name__ == '__main__':
    inputs = read_input('day4_input.txt')
    inputs = ''.join(inputs)
    total = main(inputs)
    # total = 0
    # for line in inputs:
    #     instructions = main(line)
    #     total += instructions
    #     print(f'{line} {instructions}')
        
    print(total)
