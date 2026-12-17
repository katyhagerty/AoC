#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 20:30:39 2026

@author: katyhagerty
"""

import pytest
from day7 import main, read_input

def test_day7():
    test1 = '''A is at 10606,13707
                B is +17,-161 from A
                C is -91,+60 from D
                E is at 10379,13888
                G is +0,-0 from H
                SHOVEL is between F and C
                F is at 9960,13817
                D is between E and B'''
    inputs = test1.split('\n')
    inputs = [i.strip() for i in inputs]
    assert main(inputs) == (10185,13797)
    
    inputs = read_input('day7_input.txt')
    assert main(inputs) == (13317,17582)
    
if __name__ == "__main__":
    exit_code = pytest.main(["-v", __file__])
    print(f"Pytest finished with exit code: {exit_code}")