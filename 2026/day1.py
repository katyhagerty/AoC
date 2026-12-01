# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 12:25:53 2026

@author: ap572e
"""

def read_input(path):
    with open(path, 'r') as file:
       inputs = file.readlines()
       
    inputs = [i.strip() for i in inputs]
    return inputs
   
def find_top_3(inputs):
    '''
    Find top 3 most common numbers in list

    Parameters
    ----------
    inputs : list
        List of numbers

    Returns
    -------
    Top 3 most common numbers

    '''
    counts = dict()
    for i in set(inputs):
        counts[i] = inputs.count(i)
        
    counts = [(i,j) for i,j in counts.items()]
    counts.sort(key = lambda x:x[1], reverse=True)
    
    return [int(i) for i,j in counts[:3]]

def find_bottom_3(inputs):
    counts = dict()
    for i in set(inputs):
        counts[i] = inputs.count(i)
        
    counts = [(i,j) for i,j in counts.items()]
    counts.sort(key = lambda x:x[1])
    
    return [int(i) for i,j in counts[:3]]

if __name__ == '__main__':
    inputs = read_input(r'.\day1_input.txt')
    # a,b,c = find_top_3(inputs)
    # print(a*b*c)
    a,b,c = find_bottom_3(inputs)
    print(a*b*c)
        