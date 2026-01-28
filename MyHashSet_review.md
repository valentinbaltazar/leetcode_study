# MyHashSet.py Code Review

## What You Did Well

- **Correct hashing**: Using `key % self.size` for bucket index - this is the standard approach
- **Correct bucket initialization**: `[[] for _ in range(self.size)]` creates independent lists (not aliases)
- **Reasonable bucket count**: 1000 is a good default that balances memory and collision rate
- **Chaining for collisions**: Using lists to handle multiple keys in the same bucket is correct

## Issues to Fix

### 1. `add` Allows Duplicates (lines 17-19) - Critical Bug

A **set** by definition should not have duplicates. Your current code allows them:

```python
hs = MyHashSet()
hs.add(2)
hs.add(2)
hs.add(2)
# buckets[2] now contains [2, 2, 2]  # Wrong! Should be [2]
```

This breaks set semantics and causes issues with `remove` (only removes one copy).

**Fix:**
```python
def add(self, key):
    idx = key % self.size
    if key not in self.buckets[idx]:  # Check before adding
        self.buckets[idx].append(key)
```

### 2. `remove` Crashes if Key Missing (lines 21-23) - Critical Bug

Calling `remove()` on a non-existent key raises `ValueError`:

```python
hs = MyHashSet()
hs.remove(999)  # ValueError: list.remove(x): x not in list
```

According to typical set behavior (and LeetCode 705), remove should do nothing if the key doesn't exist.

**Fix:**
```python
def remove(self, key):
    idx = key % self.size
    if key in self.buckets[idx]:  # Check before removing
        self.buckets[idx].remove(key)
```

### 3. Test Code Structure (lines 30-38)

The test code has two issues:
1. Not wrapped in `if __name__ == '__main__':` - runs on import
2. Inconsistent indentation (line 30 has no indent)

**Fix:**
```python
if __name__ == '__main__':
    hs = MyHashSet()
    hs.add(1)
    hs.add(2)
    print(hs.contains(1))  # True
    print(hs.contains(3))  # False
    hs.add(2)
    print(hs.contains(2))  # True
    hs.remove(2)
    print(hs.contains(2))  # False
```

## Corrected Full Implementation

```python
class MyHashSet:
    """
    Implement a HashSet using only lists.

    Methods:
    - add(key): Insert key (no duplicates)
    - remove(key): Remove key if present
    - contains(key): Return True if key exists

    Use chaining for collision resolution.
    """
    def __init__(self):
        self.size = 1000
        self.buckets = [[] for _ in range(self.size)]

    def add(self, key):
        idx = key % self.size
        if key not in self.buckets[idx]:
            self.buckets[idx].append(key)

    def remove(self, key):
        idx = key % self.size
        if key in self.buckets[idx]:
            self.buckets[idx].remove(key)

    def contains(self, key):
        idx = key % self.size
        return key in self.buckets[idx]
```

## Complexity Analysis

| Operation | Average Case | Worst Case |
|-----------|--------------|------------|
| `add` | O(1) | O(n/k) |
| `remove` | O(1) | O(n/k) |
| `contains` | O(1) | O(n/k) |
| Space | O(k + n) | O(k + n) |

Where:
- n = total number of elements stored
- k = number of buckets (1000)

**Why O(n/k) worst case?**
- In the worst case, we need to scan an entire bucket
- With good hash distribution, each bucket has ~n/k elements
- With terrible hash distribution (all same bucket), it degrades to O(n)

## Suggestions for Enhancement

### 1. Add `__len__` for Size Tracking

```python
def __init__(self):
    self.size = 1000
    self.buckets = [[] for _ in range(self.size)]
    self.count = 0

def add(self, key):
    idx = key % self.size
    if key not in self.buckets[idx]:
        self.buckets[idx].append(key)
        self.count += 1

def remove(self, key):
    idx = key % self.size
    if key in self.buckets[idx]:
        self.buckets[idx].remove(key)
        self.count -= 1

def __len__(self):
    return self.count
```

### 2. Add `__iter__` for Iteration

```python
def __iter__(self):
    for bucket in self.buckets:
        for key in bucket:
            yield key

# Now you can do:
# for key in hs:
#     print(key)
```

### 3. Add `__contains__` for Pythonic `in` Operator

```python
def __contains__(self, key):
    return self.contains(key)

# Now you can do:
# if 5 in hs:
#     print("Found!")
```

### 4. Add `__repr__` for Debugging

```python
def __repr__(self):
    all_keys = [key for bucket in self.buckets for key in bucket]
    return f"MyHashSet({all_keys})"
```

### 5. Dynamic Resizing (Advanced)

Real hash tables resize when the load factor gets too high:

```python
def _resize(self):
    """Double the size when load factor exceeds 0.75"""
    if self.count > self.size * 0.75:
        old_buckets = self.buckets
        self.size *= 2
        self.buckets = [[] for _ in range(self.size)]
        self.count = 0
        for bucket in old_buckets:
            for key in bucket:
                self.add(key)

def add(self, key):
    idx = key % self.size
    if key not in self.buckets[idx]:
        self.buckets[idx].append(key)
        self.count += 1
        self._resize()  # Check if resize needed
```

## Test Cases to Add

```python
import unittest

class TestMyHashSet(unittest.TestCase):
    def test_basic_operations(self):
        hs = MyHashSet()
        hs.add(1)
        self.assertTrue(hs.contains(1))
        self.assertFalse(hs.contains(2))

    def test_no_duplicates(self):
        hs = MyHashSet()
        hs.add(1)
        hs.add(1)
        hs.add(1)
        # Should only have one 1
        idx = 1 % 1000
        self.assertEqual(hs.buckets[idx].count(1), 1)

    def test_remove_nonexistent(self):
        hs = MyHashSet()
        hs.remove(999)  # Should not crash
        self.assertFalse(hs.contains(999))

    def test_remove_existing(self):
        hs = MyHashSet()
        hs.add(5)
        self.assertTrue(hs.contains(5))
        hs.remove(5)
        self.assertFalse(hs.contains(5))

    def test_collision_handling(self):
        hs = MyHashSet()
        # 1 and 1001 hash to same bucket (both % 1000 = 1)
        hs.add(1)
        hs.add(1001)
        self.assertTrue(hs.contains(1))
        self.assertTrue(hs.contains(1001))

        hs.remove(1)
        self.assertFalse(hs.contains(1))
        self.assertTrue(hs.contains(1001))  # Should still exist

    def test_add_remove_add(self):
        hs = MyHashSet()
        hs.add(10)
        hs.remove(10)
        hs.add(10)
        self.assertTrue(hs.contains(10))

    def test_empty_set(self):
        hs = MyHashSet()
        self.assertFalse(hs.contains(0))
        self.assertFalse(hs.contains(1))
```

## Common Hash Table Interview Questions

Now that you understand basic hashing, try these related problems:

| Problem | Description | Key Concept |
|---------|-------------|-------------|
| LeetCode 706 | Design HashMap | Similar, but store key-value pairs |
| LeetCode 146 | LRU Cache | HashMap + Doubly Linked List |
| LeetCode 380 | RandomizedSet | HashMap + Array for O(1) random |
| LeetCode 432 | All O(1) Data Structure | HashMap + Doubly Linked List |

## Summary

The core hash structure is correct. The two critical bugs are exactly what interviewers look for:

1. **`add` must check for duplicates** - This is the definition of a set
2. **`remove` must handle missing keys gracefully** - Don't crash on edge cases

These bugs reveal a key principle: **always consider edge cases before modifying data structures**.

Your understanding of:
- Hash functions (modulo)
- Collision resolution (chaining)
- Bucket structure

...is solid. Just add the defensive checks and you'll have a complete LeetCode 705 solution!
