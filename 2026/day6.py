# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 13:17:14 2026

@author: ap572e
"""
import re
import numpy as np

def read_input(path):
    with open(path, 'r') as file:
       inputs = file.readlines()
    return inputs

def sort_lights(connections):
    corners = dict()
    edges = dict()
    middle = dict()
    
    for k,v in connections.items():
        if len(v) == 2:
            corners[k] = v
        elif len(v) == 3:
            edges[k] = v
        elif len(v) == 4:
            middle[k] = v
    
    return corners, edges, middle

def find_connections(inputs):
    connections = dict()
    for line in inputs:
        light, conns = line.split('-')
        light = int(light)
        conns = [int(i) for i in conns.split(',')]
        
        if light not in connections.keys():
            connections[light] = conns
        else:
            # connections[light].append(conns)
            connections[light] += conns
            
        for c in conns:
            if c not in connections.keys():
                connections[c] = [light]
            else:
                print(f'{c} {light}')
                connections[c].append(light)
        
    return connections
        
        
def main(inputs):
    
    def is_corner(i,j):
        corners = [(0,0), (0,length - 1), (length - 1, 0), (length- 1, length -1)]
        if (i,j) in corners:
            return True
        return False
    
    def is_edge(i,j):
        if i == 0 or j == 0:
            return True
        elif i == length - 1 or j == length - 1:
            return True
        return False
    
    # corners, edges, middle = sort_lights(inputs)
    connections = find_connections(inputs)
    corners, edges, middle = sort_lights(connections)
    length = int((len(corners) + len(edges) + len(middle))**(0.5))
    
    puzzle = np.empty((length,length))
    puzzle[0][0] = list(corners.keys())[0]
    
    for i in range(0, length):
        for j in range(0, length):
            if i == 0 and j == 0:
                # corner, edges = corners.popitem()
                # n = edges[0]
                pass
            
            # corners
            elif is_corner(i,j):
                neighbors = find_neighbors(i,j)
                candidates = edges[neighbor]
                for c in candiates:
                    if c in list(edges.keys()):
                        
            elif is_edge(i,j):
                pass
            else:
                pass
                
        

if __name__ == '__main__':
    inputs = read_input('day6_inputs.txt')
    print(main(inputs))