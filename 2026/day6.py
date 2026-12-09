# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 13:17:14 2026

@author: ap572e
"""
import re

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
            connections[light] = connections[light].append(conns)
            
        for c in conns:
            if c not in connections.keys():
                connections[c] = light
            else:
                connections[c] = connections[c].append(light)
        
    return connections
        
        
def main(inputs):
    # corners, edges, middle = sort_lights(inputs)
    connections = find_connections(inputs)
    corners, edges, middle = sort_lights(connections)

if __name__ == '__main__':
    inputs = read_input('day6_inputs.txt')
    print(main(inputs))