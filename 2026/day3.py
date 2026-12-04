# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 11:59:40 2026

@author: ap572e
"""
import numpy as np

def read_input(path):
    with open(path, 'r') as file:
       inputs = file.readlines()
    return [i.strip() for i in inputs]

def find_squares(row, col,inputs):
    distances = []
    squares = 0
    # x, y = inputs.shape 
    x = len(inputs[0])
    y = len(inputs)
    
    # square width constrained
    # square can only be as long as number of remaining columns
    max_length = y - row
    candidates = inputs[row][(col + 1):(col + max_length)]
    for ind, cell in enumerate(candidates):
        if cell == '#':
            distances.append(ind + 1)
        
    for d in distances:
        if (row + d) < x and (col + d) < y:
            if inputs[row + d][col] == '#' and inputs[row + d][col + d] == '#':
                squares += 1
    
    return squares    

def not_hash(row, col, inputs):
    
    if row >= len(inputs[0]) or col >= len(inputs):
        return True
    
    if inputs[row][col] == '.':
        return True
    
    return False

def find_rotated(row,col,inputs):
    distance = []
    squares = 0
    
    x = len(inputs[0])
    y = len(inputs)
    
    # candidates = inputs[(row + 1):][:(col-1)]
    # for ind, cell in enumerate(candidates):
        # if cell == '#':
            # pass
    lb = min(row + 1, x)
    for i in range(lb, x):
        for j in range(0, col):
            if inputs[i][j] == '#':
                if not_hash(i + (col -j), j + (row + i), inputs):
                    break
                elif not_hash(i + (col -j) + (row -i), j + (row + i) + (col -j), inputs):
                    break
                else: 
                    squares += 1
    
    return squares
                
def main(inputs):
    # global inputs
    total = 0
    for i, row in enumerate(inputs):
        for j, col in enumerate(row):
            if col == '#':
                squares = find_squares(i,j,inputs) 
                total += squares
    
    return total                 

def part2(inputs):
    # global inputs
    total = 0
    for i, row in enumerate(inputs):
        for j, col in enumerate(row):
            if col == '#':
                squares = find_squares(i,j,inputs) 
                rotated_squares = find_rotated(i,j,inputs)
                total += squares + rotated_squares
    
    return total      

if __name__ == '__main__':
    # global inputs
    inputs = read_input(r'./day3_input.txt')
    # inputs = np.array([list(i.strip()) for i in inputs])
    total = main(inputs)
    