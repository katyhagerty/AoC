#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec  4 13:07:35 2025

@author: katyhagerty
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
    
    return pos, str(joltage)        
    
def main(data):
    answer = 0
    for bank in data:
        bank = bank.strip()
        ind1, battery1 = find_battery(bank[:-1])
        _, battery2 = find_battery(bank[ind1 + 1:])
        
        # print(int(battery1 + battery2))
        answer += int(battery1 + battery2)
        
    return answer

if __name__ == '__main__':
    answer = main(data)
    