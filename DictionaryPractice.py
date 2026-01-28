# Example 2: Dictionary Operations Practice
def merge_dicts_with_conflict(dict1, dict2, conflict_fn):
    """
    Merge two dictionaries. When keys conflict, use conflict_fn(val1, val2)
    to determine the final value.
    
    Example:
    merge_dicts_with_conflict({'a': 1, 'b': 2}, {'b': 3, 'c': 4}, max)
    Returns: {'a': 1, 'b': 3, 'c': 4}
    """
    all_keys = list(dict1.keys()) + list(dict2.keys())
    unique_keys = set(all_keys)
    values = {}

    for key in unique_keys:
        d1 = dict1.get(key,None)
        d2 = dict2.get(key,None)

        if d1 is not None and d2 is not None:
            # we have a conflict
            values[key] = conflict_fn(d1, d2)
        else:
            # no conflict
            values[key] = d1 if d1 is not None else d2
    
    return values

from collections import defaultdict

def invert_dict(d):
    """
    Invert a dictionary. Values become keys, keys become lists of original keys.
    
    Example: {'a': 1, 'b': 2, 'c': 1}
    Returns: {1: ['a', 'c'], 2: ['b']}
    """
    
    # loop over keys and parse to new dict
    values = defaultdict(list)

    for k,v in d.items():
        values[v].append(k)

    return values




merge = merge_dicts_with_conflict({'a': 1, 'b': 2}, {'b': 3, 'c': 4}, max)
print(merge)

invert = invert_dict(merge)
print(invert)