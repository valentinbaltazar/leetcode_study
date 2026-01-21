# TimeMap.py Code Review

## What You Did Well

- **Correct data structure**: `{key: [(timestamp, val), ...]}` - organized by key first, which matches the query pattern
- **Smart reverse iteration**: Since timestamps are strictly increasing, iterating from the end finds the largest valid timestamp first
- **Handles edge cases**: Returns `""` for missing keys and when no valid timestamp exists
- **Clean `set` logic**: Just appending works because timestamps are guaranteed to be strictly increasing

## Minor Suggestions

### 1. Simplify `in self.values.keys()`

```python
# Instead of
if key not in self.values.keys():

# Just write
if key not in self.values:
```

Both work identically, but the second is more Pythonic and slightly more efficient.

### 2. Simplify `set` with `setdefault`

Instead of:
```python
def set(self, key, val, timestamp):
    if key not in self.values.keys():
        self.values[key] = [(timestamp, val)]
    else:
        self.values[key].append((timestamp, val))
```

You can write:
```python
def set(self, key, val, timestamp):
    self.values.setdefault(key, []).append((timestamp, val))
```

`setdefault` returns the existing value if the key exists, or sets and returns the default if it doesn't.

### 3. Use Binary Search for O(log n) Lookup

Your current `get` is O(n) because it iterates through all timestamps in the worst case. Since the list is sorted by timestamp, you can use binary search:

```python
from bisect import bisect_right

def get(self, key, timestamp):
    if key not in self.values:
        return ""
    pairs = self.values[key]
    # Find insertion point for (timestamp, high_value)
    # This gives us the index after all entries with timestamp <= target
    i = bisect_right(pairs, (timestamp, chr(127)))
    return pairs[i - 1][1] if i > 0 else ""
```

**How it works:**
- `bisect_right` finds where `(timestamp, chr(127))` would be inserted
- `chr(127)` is a high ASCII character, so `(timestamp, chr(127))` sorts after any `(timestamp, actual_value)`
- This gives us the index just after the last valid entry
- `i - 1` is the entry we want (if `i > 0`)

## Complexity Comparison

| Method | Your Implementation | With Binary Search |
|--------|---------------------|-------------------|
| `set()` | O(1) | O(1) |
| `get()` | O(n) | O(log n) |
| Space | O(n) | O(n) |

Where n = number of entries for a given key.

## Your Reverse Iteration Approach

Your approach of iterating backwards is clever:

```python
for i in range(len(self.values[key])-1, -1, -1):
    if self.values[key][i][0] <= timestamp:
        return self.values[key][i][1]
```

This works because:
1. Timestamps are strictly increasing, so the list is sorted
2. Starting from the end means you find the **largest** valid timestamp first
3. As soon as you find one that's `<= timestamp`, you're done

The only downside is O(n) worst-case when `timestamp` is smaller than all stored timestamps.

## Test Cases to Consider Adding

```python
import unittest

class TestTimeMap(unittest.TestCase):
    def test_basic(self):
        tm = TimeMap()
        tm.set("foo", "bar", 1)
        self.assertEqual(tm.get("foo", 1), "bar")

    def test_get_earlier_timestamp(self):
        tm = TimeMap()
        tm.set("foo", "bar", 1)
        tm.set("foo", "bar2", 4)
        self.assertEqual(tm.get("foo", 3), "bar")  # Returns value at timestamp 1

    def test_get_nonexistent_key(self):
        tm = TimeMap()
        self.assertEqual(tm.get("missing", 1), "")

    def test_get_before_any_timestamp(self):
        tm = TimeMap()
        tm.set("foo", "bar", 5)
        self.assertEqual(tm.get("foo", 3), "")  # No timestamp <= 3

    def test_multiple_keys(self):
        tm = TimeMap()
        tm.set("foo", "fooVal", 1)
        tm.set("bar", "barVal", 1)
        self.assertEqual(tm.get("foo", 1), "fooVal")
        self.assertEqual(tm.get("bar", 1), "barVal")

    def test_overwrite_same_key_different_times(self):
        tm = TimeMap()
        tm.set("key", "v1", 1)
        tm.set("key", "v2", 2)
        tm.set("key", "v3", 3)
        self.assertEqual(tm.get("key", 1), "v1")
        self.assertEqual(tm.get("key", 2), "v2")
        self.assertEqual(tm.get("key", 3), "v3")
        self.assertEqual(tm.get("key", 100), "v3")
```

## Summary

This is a **correct, working solution** that would pass LeetCode 981. Your approach demonstrates:

1. **Good data structure design** - organizing by key first matches the query pattern
2. **Understanding of the problem constraints** - leveraging strictly increasing timestamps
3. **Clever iteration strategy** - reverse iteration to find the largest valid timestamp

The binary search optimization is worth knowing for interviews where O(log n) might be explicitly required, but your O(n) solution shows solid problem-solving fundamentals.
