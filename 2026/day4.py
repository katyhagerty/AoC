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

# def make_substrings(length, line):
#     subs = []
#     for (len(line) / length)

def main(line):
    total = 0
    
    # for line in inputs:
    #     letters = set(line.split())
    #     for n in range(len(letters) + 1, len(line)):
    #         subs = [line[i:i+n] for i in range(0, len(line), n)]
    #         for s in subs:
    #             re.findall('\w', s)
    
        
    if '?' in line:
        
        if set(line) == {'?'}:
            return 1
        
        letters_ind = [[i.group(), i.start()] for i in re.finditer('\w', line)]
        
        unique_letters = set(re.findall('\w', line))
        
        for n in range(len(unique_letters), len(line)):
            
            # Index of letter when line is split into substrings of len n
            rel_ind = [[i[0], i[1] % n] for i in letters_ind]
            ind = [i[1] for i in list(set(rel_ind))]
            
            # Looking for case where substrings don't have different letters at same index
            if len(set(ind)) == len(ind):
                return n                
    
    else:
        total += len(set(line))
                
    return total


if __name__ == '__main__':
    inputs = read_input('day4_input.txt')
    total = 0
    for line in inputs:
        instructions = main(line)
        total += instructions
        print(f'{line} {instructions}')
        
    print(total)
