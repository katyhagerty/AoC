# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 15:02:55 2026

@author: ap572e
"""

import pytest
from day3 import main

def test_day3():
    test1 = '#..#\n.##.\n.##.\n#..#'.split('\n')
    test2 = '#...#\n.....\n..#.#\n.....\n#.#.#'.split('\n')
    test3 = '#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#'.split('\n')
    test4 = '.##..\n.##.#\n.....\n#.##.\n..##.'.split('\n')
    test5 =  '#.#.#\n.....\n#.#.#\n.....\n#.#.#'.split('\n')
    test6 = '#####\n#####\n#####\n#####\n#####'.split('\n')
    
    assert main(test1) == 2
    assert main(test2) == 2
    assert main(test3) == 2
    assert main(test4) == 2
    assert main(test5) == 5
    assert main(test6) == 30
    
    
import pytest

if __name__ == "__main__":
    exit_code = pytest.main(["-v"])
    print(f"Pytest finished with exit code: {exit_code}")
