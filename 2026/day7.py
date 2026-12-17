#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 20:32:16 2026

@author: katyhagerty
"""

import re

def read_input(path):
    with open(path, 'r') as file:
       inputs = file.readlines()
    return [i.strip() for i in inputs]

def sort_type(line):
    if re.match('\w is at \d+\,\d+', line):
        return 1
    elif 'from' in line:
        return 2
    else:
        return 3

def find_values(letter):
    
    line = find_line(letter)
    
    if re.match('\w+ is at \d+\,\d+', line):
        matches = re.search('(\w+) is at (\d+)\,(\d+)', line)
        letter = matches.group(1)
        coords = (int(matches.group(2)),int(matches.group(3)))
        loc[letter] = coords
        return coords
        
        # inputs.pop(line)
    elif 'from' in line:
        matches = re.search('(\w+) is (\-\d+|\+\d+),(\-\d+|\+\d+) from (\w+)',line)
        letter = matches.group(1)
        x,y = (int(matches.group(2)), int(matches.group(3)))
        ref = matches.group(4)
        ref_x,ref_y = find_values(ref)
        
        loc[letter] = (x,y)
        loc[ref] = (ref_x,ref_y)
        
        return ref_x + x, ref_y + y
        
        # if loc[ref]: 
        #     return (loc[ref][0] + coords[0], loc[ref][1] + coords[1])
        # else:
        #     return find_values(ref)
        
    elif 'between' in line:
        matches = re.search('(\w+) is between (\w+) and (\w+)',line)
        letter = matches.group(1)
        point1 = matches.group(2)
        point2 = matches.group(3)
        
        x1, x2 = find_values(point1)
        y1, y2 = find_values(point2)
        
        loc[point1] = (x1,x2)
        loc[point2] = (y1,y2)
        loc[letter] = (0.5 * (x1 + y1), 0.5 * (x2 + y2))
        
        return (0.5 * (x1 + y1), 0.5 * (x2 + y2))
    
def find_line(letter):
    for i in inputs:
        if re.search('(\w+)',i).group(1) == letter: 
            line = i
    return line   
    
def main(inputs):
    inputs.sort(key=sort_type)
            
    # find_values('SHOVEL')

    
    loc = dict()
    x,y = find_values('SHOVEL')
            
    return (x,y)

def part2(inputs):
    global loc 
    loc = dict()
    for i in inputs:
        letter = re.search('(\w+)',i).group(1)
        x,y = find_values(letter)
        loc[letter] = (x,y)
        
    return loc['X']
        
        

if __name__ == '__main__':
    global inputs
    inputs = read_input('day7_input.txt')
    # print(main(inputs))
    print(part2(inputs))