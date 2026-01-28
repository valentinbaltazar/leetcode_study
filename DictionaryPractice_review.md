# DictionaryPractice.py Code Review

## What You Did Well

### `merge_dicts_with_conflict`
- Correctly handles conflicts using the provided function
- Uses `.get()` with default value for safe key access
- Logic for combining unique keys from both dictionaries works

### `invert_dict`
- **Excellent use of `defaultdict(list)`** - this is exactly the right tool for this problem
- Clean, simple, readable implementation
- Correctly handles multiple keys mapping to the same value

## Issues to Fix

### 1. `None` Sentinel Problem (lines 16-24) - Edge Case Bug

Using `None` as "key not present" fails when `None` is an actual value in the dictionary:

```python
dict1 = {'a': None, 'b': 2}
dict2 = {'a': 5}

merge_dicts_with_conflict(dict1, dict2, max)

# What your code does:
# d1 = dict1.get('a', None)  → None (but 'a' IS in dict1!)
# d2 = dict2.get('a', None)  → 5
# d1 is None, so code thinks "no conflict"
# Returns {'a': 5}

# What should happen:
# 'a' is in BOTH dicts → conflict!
# Should call: conflict_fn(None, 5)
```

**Fix using `in` operator instead of checking for `None`:**

```python
def merge_dicts_with_conflict(dict1, dict2, conflict_fn):
    result = {}
    all_keys = dict1.keys() | dict2.keys()  # Union of keys

    for key in all_keys:
        in_d1 = key in dict1
        in_d2 = key in dict2

        if in_d1 and in_d2:
            result[key] = conflict_fn(dict1[key], dict2[key])
        elif in_d1:
            result[key] = dict1[key]
        else:
            result[key] = dict2[key]

    return result
```

### 2. Simpler Merge Approach

An even cleaner solution - start with a copy, then handle conflicts:

```python
def merge_dicts_with_conflict(dict1, dict2, conflict_fn):
    result = dict1.copy()
    for key, val2 in dict2.items():
        if key in result:
            result[key] = conflict_fn(result[key], val2)
        else:
            result[key] = val2
    return result
```

**Benefits:**
- No set creation
- No iteration over keys that don't need checking
- Clearer intent

### 3. Import at Top of File (line 28)

Python convention (PEP 8) is to put all imports at the top of the file:

```python
# Line 1-2 of file:
from collections import defaultdict

# ... rest of code
```

### 4. Test Code Structure (lines 49-53)

Should be wrapped to prevent running on import:

```python
if __name__ == '__main__':
    merge = merge_dicts_with_conflict({'a': 1, 'b': 2}, {'b': 3, 'c': 4}, max)
    print(merge)

    invert = invert_dict(merge)
    print(invert)
```

## Minor Style Suggestions

### Spacing Around Operators (PEP 8)

```python
# Current (lines 16-17)
d1 = dict1.get(key,None)
for k,v in d.items():

# PEP 8 style - space after comma
d1 = dict1.get(key, None)
for k, v in d.items():
```

### Unnecessary List Conversion (line 11)

```python
# Current - creates unnecessary intermediate lists
all_keys = list(dict1.keys()) + list(dict2.keys())
unique_keys = set(all_keys)

# Better - set union directly
unique_keys = set(dict1.keys()) | set(dict2.keys())

# Best - Python 3 dict_keys support set operations directly!
unique_keys = dict1.keys() | dict2.keys()
```

## Complexity Analysis

| Function | Time Complexity | Space Complexity |
|----------|-----------------|------------------|
| `merge_dicts_with_conflict` | O(n + m) | O(n + m) |
| `invert_dict` | O(n) | O(n) |

Where n = size of dict1 (or input dict), m = size of dict2.

## Corrected Full Implementation

```python
from collections import defaultdict


def merge_dicts_with_conflict(dict1, dict2, conflict_fn):
    """
    Merge two dictionaries. When keys conflict, use conflict_fn(val1, val2)
    to determine the final value.

    Example:
    merge_dicts_with_conflict({'a': 1, 'b': 2}, {'b': 3, 'c': 4}, max)
    Returns: {'a': 1, 'b': 3, 'c': 4}
    """
    result = dict1.copy()
    for key, val2 in dict2.items():
        if key in result:
            result[key] = conflict_fn(result[key], val2)
        else:
            result[key] = val2
    return result


def invert_dict(d):
    """
    Invert a dictionary. Values become keys, keys become lists of original keys.

    Example: {'a': 1, 'b': 2, 'c': 1}
    Returns: {1: ['a', 'c'], 2: ['b']}
    """
    values = defaultdict(list)
    for k, v in d.items():
        values[v].append(k)
    return values


if __name__ == '__main__':
    merge = merge_dicts_with_conflict({'a': 1, 'b': 2}, {'b': 3, 'c': 4}, max)
    print(merge)  # {'a': 1, 'b': 3, 'c': 4}

    invert = invert_dict(merge)
    print(invert)  # {1: ['a'], 3: ['b'], 4: ['c']}
```

## Test Cases to Add

```python
import unittest

class TestMergeDicts(unittest.TestCase):
    def test_no_conflict(self):
        result = merge_dicts_with_conflict({'a': 1}, {'b': 2}, max)
        self.assertEqual(result, {'a': 1, 'b': 2})

    def test_all_conflict(self):
        result = merge_dicts_with_conflict({'a': 1}, {'a': 5}, max)
        self.assertEqual(result, {'a': 5})

    def test_with_none_value(self):
        # This is the edge case that catches the None sentinel bug
        result = merge_dicts_with_conflict({'a': None}, {'a': 5}, lambda x, y: y)
        self.assertEqual(result, {'a': 5})  # Should call conflict_fn

    def test_none_only_in_one_dict(self):
        result = merge_dicts_with_conflict({'a': None}, {'b': 5}, max)
        self.assertEqual(result, {'a': None, 'b': 5})

    def test_empty_dicts(self):
        self.assertEqual(merge_dicts_with_conflict({}, {}, max), {})
        self.assertEqual(merge_dicts_with_conflict({'a': 1}, {}, max), {'a': 1})
        self.assertEqual(merge_dicts_with_conflict({}, {'a': 1}, max), {'a': 1})

    def test_custom_conflict_fn(self):
        result = merge_dicts_with_conflict({'a': 1}, {'a': 5}, min)
        self.assertEqual(result, {'a': 1})

        result = merge_dicts_with_conflict({'a': 1}, {'a': 5}, lambda x, y: x + y)
        self.assertEqual(result, {'a': 6})


class TestInvertDict(unittest.TestCase):
    def test_simple(self):
        result = invert_dict({'a': 1, 'b': 2})
        self.assertEqual(dict(result), {1: ['a'], 2: ['b']})

    def test_duplicate_values(self):
        result = invert_dict({'a': 1, 'b': 1, 'c': 1})
        self.assertEqual(set(result[1]), {'a', 'b', 'c'})

    def test_empty(self):
        self.assertEqual(dict(invert_dict({})), {})

    def test_mixed_value_types(self):
        result = invert_dict({'a': 1, 'b': 'x', 'c': 1})
        self.assertEqual(result[1], ['a', 'c'])
        self.assertEqual(result['x'], ['b'])
```

## Useful Conflict Functions

Here are some common conflict resolution functions you can use:

```python
# Take maximum value
merge_dicts_with_conflict(d1, d2, max)

# Take minimum value
merge_dicts_with_conflict(d1, d2, min)

# Sum values
merge_dicts_with_conflict(d1, d2, lambda x, y: x + y)

# Keep first (dict1 wins)
merge_dicts_with_conflict(d1, d2, lambda x, y: x)

# Keep second (dict2 wins)
merge_dicts_with_conflict(d1, d2, lambda x, y: y)

# Keep both as list
merge_dicts_with_conflict(d1, d2, lambda x, y: [x, y])

# Concatenate strings
merge_dicts_with_conflict(d1, d2, lambda x, y: f"{x},{y}")
```

## Summary

| Function | Verdict | Main Issue |
|----------|---------|------------|
| `merge_dicts_with_conflict` | Works but fragile | `None` sentinel fails when `None` is an actual value |
| `invert_dict` | Excellent | Just move import to top of file |

Your `invert_dict` is clean and idiomatic Python - exactly how it should be written. The `merge_dicts_with_conflict` needs one key fix: use the `in` operator to check key existence instead of comparing values to `None`.

Key learning: **Never use a value (like `None`) as a sentinel for "not present" when that value could legitimately appear in the data.** Use `key in dict` instead.
