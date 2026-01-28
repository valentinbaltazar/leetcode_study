# Example 2: Recent Counter (uses deque)
from collections import deque

class RecentCounter:
    """
    Count events in a sliding time window.
    
    - ping(timestamp): Record event at timestamp, return count of events 
                       in last 3000 milliseconds (inclusive)
    
    Timestamps are strictly increasing.
    """
    def __init__(self):
        self.q = deque()
    
    def ping(self, p):
        self.q.append(p)

        # clean up the front of the que to maintain dt 3000 ms
        while self.q[0] < (p - 3000):
            self.q.popleft()
        
        return len(self.q)





if __name__ == '__main__':
    # Test yourself:
    rc = RecentCounter()
    print(rc.ping(1))     # 1
    print(rc.ping(100))   # 2
    print(rc.ping(3001))  # 3
    print(rc.ping(3002))  # 3 (timestamp 1 is now outside window)