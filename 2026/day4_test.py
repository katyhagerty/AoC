# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 15:02:55 2026

@author: ap572e
"""

import pytest
from day4 import main

def test_day4():
    assert main('rgbrgbrgbr') == 3
    assert main('?rv') == 2
    assert main('o??v???y') == 5
    assert main('??bg?v??') == 4
    assert main('??b?????') == 1
    assert main('???') == 1
    
    assert main('o?o??v?') == 2
    assert main('v???r?b') == 5 # vb??r vb??r
    assert main('v?y') == 3
    assert main('?b?rogo') == 6 # oborog o
    assert main('bgg') == 3

if __name__ == "__main__":
    exit_code = pytest.main(["-v", __file__])
    print(f"Pytest finished with exit code: {exit_code}")
