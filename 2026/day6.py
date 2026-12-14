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
                # print(f'{c} {light}')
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
    
    def find_neighbors(i,j):
        neighbors = [(i, j - 1),
                     (i, j + 1),
                     (i - 1, j),
                     (i + 1, j)
                    ]
        matches = []
        for x,y in neighbors:
            if x < 0 or y < 0:
                continue
            elif x >= len(puzzle) or y >= len(puzzle):
                continue
            else:
                val = puzzle[x][y]
                if val is not None: 
                    # val = connections[puzzle[x][y]]
                    matches.append(puzzle[x][y])
                
        return matches

    def scrub(match):
        for k,v in connections.items():
            if match in v:
                v.remove(match)
        
                
                
    # corners, edges, middle = sort_lights(inputs)
    connections = find_connections(inputs)
    corners, edges, middle = sort_lights(connections)
    length = int((len(corners) + len(edges) + len(middle))**(0.5))
    
    # puzzle = np.empty((length,length))
    # puzzle =  [['.'] * length] * length
    puzzle = [[None for _ in range(length)] for _ in range(length)]
    start = list(corners.keys())[0]
    puzzle[0][0] = start
    edge1, edge2 = corners[start]
    puzzle[0][1] = edge1
    puzzle[1][0] = edge2

    scrub(start)
    scrub(edge1)
    scrub(edge2)
    
    # corners.pop(start)
    # edges[edge1].remove(start)
    # edges[edge2].remove(start)
    
    for i in range(0, length):
        for j in range(0, length):
            # if i == 0 and j == 0:
            #     # corner, edges = corners.popitem()
            #     # n = edges[0]
            #     pass
            if puzzle[i][j] is not None:
                continue
            # corners
            elif is_corner(i,j):
                neighbors = find_neighbors(i,j)
                candidates = edges[neighbors[0]]
                for match in candidates:
                    if match in list(corners.keys()):
                    #    puzzle[i].insert(j,c)
                        puzzle[i][j] = match
            elif is_edge(i,j):
                # neighbors = find_neighbors(i,j)
                # match = set(neighbors).intersection(set(list(edges.keys())))
                neighbors = find_neighbors(i,j)
                if len(neighbors) == 1:
                    candidates = connections[neighbors[0]]
                    for c in candidates:
                        if c in list(edges.keys()):
                            match = c
                elif len(neighbors) > 1:
                    a,b = find_neighbors(i,j)
                    match1 = connections[a]
                    match2 = connections[b]
                    match = set(match1).intersection(set(match2))
                    match = list(match)[0]
                puzzle[i][j] = match
                # puzzle[i].insert(j,match)
            else:
                a,b = find_neighbors(i,j)
                match1 = connections[a]
                match2 = connections[b]
                match = set(match1).intersection(set(match2))
                match = list(match)[0]
                puzzle[i][j] = match
                # puzzle[i].insert(j,list(match)[0])
            
            scrub(match)

    middle = (length - 1) // 2
    return puzzle[middle][middle], puzzle
                
def part2(puzzle, coords):
    
    def find_ij(value,puzzle):
        for i in range(len(puzzle)):
            for j in range(len(puzzle[0])):
                if puzzle[i][j] == value:
                    return i,j
                
    def find_offset(value,puzzle):
        i,j = find_ij(value,puzzle)
        x,y = coords[value]
        return (x-i, y-j)
    
    def find_orientation(puzzle, coords):
        a,b,c = coords.keys()
        if find_offset(a,puzzle) == find_offset(b,puzzle) == find_offset(c,puzzle):
            return puzzle, find_offset(a,puzzle)
        else:
            puzzle = np.rot90(puzzle)
            # return part2(puzzle, coords)
            return find_orientation(puzzle,coords)
        
    _, puzzle = main(puzzle)
    puzzle = np.array(puzzle)
    puzzle, offset = find_orientation(puzzle,coords)
    return puzzle, offset
    # i,j = find_ij(2026)
    # x,y = offset
    # return i + x, j + y

if __name__ == '__main__':
    # inputs = read_input('day6_inputs.txt')
    # print(main(inputs))
    test1 = ['7-8', '6-9,8', '1-4,6', '5-7,6,2', '9-2,4', '3-1', '8-3']
    # print(main(test1))
    coords = {
        1: (11,20),
        2: (10,22),
        3: (12,20)
        }
    
    puzzle, offset = part2(test1, coords)