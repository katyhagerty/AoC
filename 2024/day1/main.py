# -*- coding: utf-8 -*-
"""
Created on Tue Dec 17 13:04:39 2024

@author: ap572e
"""

def read_input(filename):
    with open(filename, 'r') as f:
        text = f.readlines()
    
    return text

def part1():
    data = read_input('input.txt')
    list1 = []
    list2 = []
    result = 0 
    
    for line in data:
        left, right = line.split()
        list1.append(int(left))
        list2.append(int(right))
    
    list1.sort()
    list2.sort()
    
    for i,v in enumerate(list1):
        result += abs(list1[i] - list2[i])
    
    return result

def part2():
    data = read_input('input.txt')
    list1 = []
    list2 = []
    result = 0 
    
    for line in data:
        left, right = line.split()
        list1.append(int(left))
        list2.append(int(right))
    
    list1.sort()
    list2.sort()
    
    for i,v in enumerate(list1):
        count = list2.count(v)
        result += count * v
    
    return result    

    
    
if __name__ == '__main__':
    # result = part1()
    result2 = part2()
        
        
    