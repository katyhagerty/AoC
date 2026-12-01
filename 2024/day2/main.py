# -*- coding: utf-8 -*-
"""
Created on Tue Dec 17 14:21:08 2024

@author: ap572e
"""


def read_input(filename):
    with open(filename, 'r') as f:
        text = f.readlines()
    
    return text

def issafe(report):
    if sorted(report) != report and sorted(report, reverse=True) != report:
        return False
    
    for i in range(len(report) - 1):
        diff = abs(report[i] - report[i + 1])
        if diff == 0 or diff > 3:
            return False
            
    return True                     

def part1():
    data = read_input('input.txt')
    result = 0
    for report in data:
        report = [int(i) for i in report.split()]
        if issafe(report):
            result += 1
            
    return result

def issafe2(report):
    for i,v in enumerate(report):
        new_report = report.copy()
        new_report.pop(i)
        if issafe(new_report):
            return True
    
    return False       

def part2():
    data = read_input('input.txt')
    result = 0
    for report in data:
        report = [int(i) for i in report.split()]
        if issafe(report):
            result += 1
        elif issafe2(report):
            result += 1           
           
    return result
    
if __name__ == '__main__':
    # result1 = part1()
    result2 = part2()