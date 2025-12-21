#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec  4 13:07:35 2025

@author: katyhagerty

How would this be solved recursively?
"""

import re

with open('input.txt', 'r') as f:
    data = f.readlines()
    f.close()
    
def find_battery(candidates):
    joltage = 0
    pos = 0
    for i, battery in enumerate(candidates):
        battery = int(battery)
        if battery > joltage:
            joltage = battery
            pos = i
    
    return str(joltage)        
    
def main(data):
    answer = 0
    for bank in data:
        bank = bank.strip()
        total_jolt = ''
        lb = 0
        ub = len(bank) - 12 + 1
        while len(total_jolt) < 12:
            substring = bank[lb:ub]
            battery = find_battery(substring)
            # _, battery2 = find_battery(bank[ind1 + 1:])
            total_jolt = total_jolt + battery
            lb = bank.find(battery, lb, ub) + 1
            ub += 1
            
        
        # print(int(battery1 + battery2))
        # print(total_jolt)
        answer += int(total_jolt)
        
    return answer

if __name__ == '__main__':
    answer = main(data)
    