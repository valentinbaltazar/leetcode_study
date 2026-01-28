# Example 3: Group Anagrams Helper
from collections import defaultdict

def group_anagrams(words):
    """
    Group words that are anagrams of each other.
    Return list of groups (each group is a list of words).
    
    Example: ["eat", "tea", "tan", "ate", "nat", "bat"]
    Returns: [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]
    """
    
    groups = defaultdict(list)

    for word in words:
        k = sorted(word)
        groups[''.join(k)].append(word)
    
    return groups


if __name__ == '__main__':
    ex1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
    grams = group_anagrams(ex1)
    print(grams)