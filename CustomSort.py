from collections import defaultdict

# Example 1: Custom sorting practice
def sort_by_multiple_criteria(items):
    """
    Sort list of (name, age, score) tuples by:
    1. Score descending
    2. Age ascending
    3. Name alphabetically
    
    Example: [("Alice", 25, 90), ("Bob", 25, 90), ("Charlie", 20, 90)]
    Returns: [("Charlie", 20, 90), ("Alice", 25, 90), ("Bob", 25, 90)]
    """
    return sorted(items, key=lambda x: (-x[2], x[1], x[0]))

# Example 2: Implement a leaderboard
class Leaderboard:
    """
    Track scores for players.
    - add_record(player_name, age): Logs player info
    - add_score(player_name, score): Add score to player's total
    - top(k): Return sum of scores of top k players
    - reset_score(player_name): Reset player's score to 0
    """
    def __init__(self):
        self.record = defaultdict(int)
        self.scores = defaultdict(int)
    
    def add_record(self, player_name, age):
        self.record[player_name] = age
    
    def add_score(self, player_name, score):
        self.scores[player_name] += score
    
    def top(self, k):
        return sum(sorted(self.scores.values())[-k:])
    
    def reset_score(self, player_name):
        self.scores[player_name] = 0
    
    def get_sorted_records(self):
        """
        Return records sorted by:
        1. Score descending
        2. Age ascending
        3. Name alphabetically
        """
        # Combine player data: (name, age, score)
        combined = [
            (name, self.record[name], self.scores[name])
            for name in self.scores
        ]
        return sorted(combined, key=lambda x: (-x[2], x[1], x[0]))


if __name__ == '__main__':
    # Test sort_by_multiple_criteria function
    print("=== Testing sort_by_multiple_criteria ===")
    items = [("Alice", 25, 90), ("Bob", 25, 90), ("Charlie", 20, 90)]
    result = sort_by_multiple_criteria(items)
    print(f"Input: {items}")
    print(f"Sorted: {result}")

    # Test Leaderboard class
    print("\n=== Testing Leaderboard ===")
    lb = Leaderboard()

    # Add records (player_name, age)
    lb.add_record("Alice", 25)
    lb.add_record("Bob", 30)
    lb.add_record("Charlie", 20)
    lb.add_record("Diana", 25)

    # Add scores
    lb.add_score("Alice", 50)
    lb.add_score("Bob", 75)
    lb.add_score("Charlie", 75)
    lb.add_score("Diana", 50)
    lb.add_score("Alice", 25)  # Alice now has 75

    print(f"Top 2 scores sum: {lb.top(2)}")  # 75 + 75 = 150
    print(f"Top 3 scores sum: {lb.top(3)}")  # 75 + 75 + 75 = 225

    # Test get_sorted_records
    print("\nSorted records (by score desc, age asc, name alpha):")
    for name, age, score in lb.get_sorted_records():
        print(f"  {name}: age={age}, score={score}")

    # Test reset
    lb.reset_score("Bob")
    print(f"\nAfter resetting Bob, top 2 sum: {lb.top(2)}")  # 75 + 75 = 150

    print("\nSorted records after reset:")
    for name, age, score in lb.get_sorted_records():
        print(f"  {name}: age={age}, score={score}")