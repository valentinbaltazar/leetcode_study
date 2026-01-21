# Example 1: Implement a SortedList class

from bisect import bisect_left
import unittest

class SortedList:
    """
    A list that maintains sorted order on insertion.
    
    Methods:
    - add(val): Insert val in sorted position
    - remove(val): Remove first occurrence of val
    - __contains__(val): Check if val exists (use binary search)
    - get_range(low, high): Return all values where low <= val < high
    """

    def __init__(self):
        self.values = []
    
    def add(self, val):
        x = bisect_left(self.values, val)
        self.values.insert(x, val)
    
    def remove(self, val):
        x = bisect_left(self.values, val)
        if x < len(self.values) and self.values[x] == val:
            self.values.pop(x)
        else:
            raise ValueError(f"{val} not in list")
    
    def __contains__(self, val):
        x = bisect_left(self.values, val)
        if x < len(self.values) and self.values[x] == val:
            return True
        else:
            return False
    
    def get_range(self, low, high):
        l = bisect_left(self.values, low)
        h = bisect_left(self.values, high)

        return self.values[l:h]

class TestCases(unittest.TestCase):

    def test_add_first(self):
        sl = SortedList()
        x = 3
        sl.add(x)
        self.assertEqual(x,sl.values[0])



if __name__ == '__main__':
    # Test yourself:
    sl = SortedList()
    sl.add(5)
    sl.add(2)
    sl.add(8)
    sl.add(2)
    # print(list(sl))  # [2, 2, 5, 8]
    print(3 in sl)   # False
    print(sl.get_range(2, 6))  # [2, 2, 5]
    print("done")

    unittest.main()