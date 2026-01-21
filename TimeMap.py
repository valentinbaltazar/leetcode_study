# Example 2: Implement a TimeMap (similar to LeetCode 981)
class TimeMap:
    """
    Store key-value pairs with timestamps.
    
    - set(key, value, timestamp): Store value at key with given timestamp
    - get(key, timestamp): Return value with largest timestamp <= given timestamp
                          Return "" if no such value exists
    
    Timestamps are strictly increasing for each key.
    """
    
    def __init__(self):
        self.values = {}
    
    def set(self, key, val, timestamp):
        if key not in self.values.keys():
            # we create it
            self.values[key] = [(timestamp, val)]
        else:
            # we add to dict
            self.values[key].append((timestamp, val))

    def get(self, key, timestamp):
        if key not in self.values.keys():
            return ""
        # iterate over keys
        for i in range(len(self.values[key])-1, -1, -1):
            # check timestamp
            if self.values[key][i][0] <= timestamp:
                return self.values[key][i][1]
        return ""







if __name__ == '__main__':
    # Test yourself:
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    tm.set("foo", "bar2", 4)
    print(tm.get("foo", 1))  # "bar"
    print(tm.get("foo", 3))  # "bar" (largest timestamp <= 3)
    print(tm.get("foo", 4))  # "bar2"
    print(tm.get("foo", 5))  # "bar2"