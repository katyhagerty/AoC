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
    
def main(inputs):
    # global inputs
    total = 0
    for i, row in enumerate(inputs):
        for j, col in enumerate(row):
            if col == '#':
                squares = find_squares(i,j,inputs)
                total += squares
    
    return total                 
    

if __name__ == '__main__':
    # global inputs
    inputs = read_input(r'./day3_input.txt')
    # inputs = np.array([list(i.strip()) for i in inputs])
    total = main(inputs)
    