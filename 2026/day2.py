# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 11:52:48 2026

@author: ap572e
"""

import time
import timeit
import collections 

def read_input(path):
    with open(path, 'r') as file:
       inputs = file.read()
       
    return inputs.strip()

# def find_distance(program):
#     distance = 0
#     start = 'r'
#     program = start + program
#     pattern = 'roygbvroygbv'
#     # steps = {'rr': 6,
#     #          'oo': 6,
#     #          'yy': 6,
#     #          'gg': 6,
#     #          'bb': 6,
#     #          'vv': 6,
#     #          }
#     steps = dict()
    
#     for ind, start in enumerate(program[:-1]):
#         end = program[ind+1]
#         step = start + end
#         if step in steps:
#             distance += steps[step]
#         else:
#             start_i = pattern.index(start)
#             end_i = pattern.index(end, start_i + 1)
#             new_step = end_i - start_i
#             steps[step] = new_step
#             distance += new_step
            
#     return distance

def find_distance(program):
    distance = 0
    program = 'r' + program
    key = {'r': 0,
            'o': 1, 
            'y': 2, 
            'g': 3,
            'b': 4,
            'v': 5,
        }
    
    for ind, start in enumerate(program[:-1]):
        end = program[ind + 1]
        new_step = key[end] - key[start]
        
        if new_step <= 0:
            new_step += 6
            
        distance += new_step
        
    return distance

def rearrange(program):
    
    ideal = 'rvbgyo'
    transitions = ''
    key = {'r': 0,
            'o': 1, 
            'y': 2, 
            'g': 3,
            'b': 4,
            'v': 5,
        }
    program = 'r' + program
    counts = collections.Counter(program)
    distance = 0
    
    for color in ideal:
        step = counts.get(color, 0)
        
        if step > 0:
            distance += (counts.get(color,0) - 1) * 6
            transitions = transitions + color
    
    for ind, start in enumerate(transitions[:-1]):
        end = transitions[ind + 1]
        step = key[end] - key[start]
        if step < 0:
            step += 6
        distance += step 
        
    return distance
    

if __name__ == '__main__':
    program = read_input(r'./day2_input.txt')
    
    # start = time.perf_counter()
    # print(find_distance(program))
    # total_time = timeit.timeit(lambda: find_distance(program), number=1000)
    # end = time.perf_counter()
    
    # print(f"Elapsed time: {total_time:.8f} seconds")
    
    start = time.perf_counter()
    print(rearrange(program))
    total_time = timeit.timeit(lambda: rearrange(program), number=1000)
    end = time.perf_counter()
    
    print(f"Elapsed time: {total_time:.8f} seconds")
