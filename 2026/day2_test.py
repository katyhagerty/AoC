# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 15:02:55 2026

@author: ap572e
"""

import pytest
from day2 import find_distance, rearrange

def test_day2():
    assert find_distance('roygbv') == 11
    assert find_distance('vbgyor') == 30
    assert find_distance('vvvvvv') == 35
    assert rearrange('vrvbvg') == 33
    assert rearrange('groovyyoyo') == 55
    assert rearrange('roygbvroygbvroygbv') == 103
    
import pytest

if __name__ == "__main__":
    exit_code = pytest.main(["-v"])
    print(f"Pytest finished with exit code: {exit_code}")
