#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Dec  6 21:38:48 2025

@author: katyhagerty
"""

import itertools

with open('input.txt', 'r') as f:
    # data = f.readlines()
    data = f.read().splitlines()
    f.close()

def find_neighbors(i, j):
    neighbors = {}
    
    rows = {
            'upper': -1, 
            'middle': 0, 
            'lower': 1
            }
    
    columns = {
                'left': -1, 
                'center': 0, 
                'right': 1}
    
    positions = itertools.product(rows.keys(), columns.keys())
    data_rows, data_columns = len(data), len(data[0])
    
    for r,c in positions:
        row_offset = i + rows[r]
        column_offset = j + columns[c]
        
        if 0 <= row_offset < data_rows and 0 <= column_offset < data_columns:
            # print(row_offset)
            # print(column_offset)
            # print('')
            neighbors[f'{r}_{c}'] = data[row_offset][column_offset]        
    
    # neighbors.pop('middle_center')
    
    return neighbors
    
def main(data):
    answer = 0
    for i, line in enumerate(data):
        # test_r = ''
        
        for j, _ in enumerate(line):
            neighbors = find_neighbors(i, j)
        
            neighbor_values = list(neighbors.values())
            no_rolls = neighbor_values.count('@')
            
            if neighbors['middle_center'] == '@' and no_rolls < 5:
                # test_r = test_r + 'x'
                
                answer += 1
            # else:
                # test_r = test_r + data[i][j]
        
        # print(test_r)
            
                
    return answer

if __name__ == '__main__':
    answer = main(data)
    