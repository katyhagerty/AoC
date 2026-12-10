# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 15:02:55 2026

@author: ap572e
"""

import pytest
from day5 import main, part2

# def test_day4():
#     assert main(['[9]', '[*9]', '[/2]', '[1->9]', '[oct]', '[bksp]']) == 4268
    
def test_part2():
    assert part2(['[9]', '[*9]', '[/2]', '[1->9]', '[oct]', '[bksp]']) == 35332647

if __name__ == "__main__":
    exit_code = pytest.main(["-v", __file__])
    print(f"Pytest finished with exit code: {exit_code}")
