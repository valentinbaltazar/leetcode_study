# GroupAnagrams.py Code Review

## What You Did Well

- **Correct use of `defaultdict`** for grouping - no need to check if key exists
- **Correct key strategy**: Sorting characters ensures anagrams produce the same key
- **Clean and simple** approach that's easy to understand

## Issue to Fix

### Return Type Mismatch (line 19)

The docstring says "Return **list** of groups" but you return the entire `defaultdict`:

```python
# Current - returns defaultdict
return groups

# Fix - returns list of groups as documented
return list(groups.values())
```

**Difference in output:**
```python
# Current output:
defaultdict(<class 'list'>, {'aet': ['eat', 'tea', 'ate'], 'ant': ['tan', 'nat'], 'abt': ['bat']})

# Expected output (per docstring):
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```

## Minor Suggestions

### Combine Lines 16-17

```python
# Current
k = sorted(word)
groups[''.join(k)].append(word)

# Option 1: One line
groups[''.join(sorted(word))].append(word)

# Option 2: Tuple key (no join needed, slightly faster)
groups[tuple(sorted(word))].append(word)
```

Using a tuple as the key avoids the string join operation, though the difference is minimal.

## Complexity Analysis

| Aspect | Complexity | Explanation |
|--------|------------|-------------|
| Time | O(n * k log k) | n words, each sorted in O(k log k) |
| Space | O(n * k) | Store all words in groups |

Where n = number of words, k = maximum word length.

## Alternative: O(n * k) Solution

Instead of sorting (O(k log k) per word), you can use character frequency as the key:

```python
def group_anagrams_fast(words):
    groups = defaultdict(list)

    for word in words:
        # Create frequency tuple: (count_a, count_b, ..., count_z)
        count = [0] * 26
        for char in word:
            count[ord(char) - ord('a')] += 1
        groups[tuple(count)].append(word)

    return list(groups.values())
```

This is O(k) per word instead of O(k log k), which matters for very long words.

---

# Challenges to Implement

Here are progressively harder challenges to extend your learning:

## Challenge 1: Are Two Words Anagrams?

```python
def are_anagrams(word1, word2):
    """
    Return True if word1 and word2 are anagrams of each other.

    Examples:
        are_anagrams("listen", "silent") -> True
        are_anagrams("hello", "world") -> False
        are_anagrams("a", "a") -> True

    Hint: Two approaches - sorting or character counting.
    """
    pass
```

**Difficulty**: Easy

---

## Challenge 2: Find All Anagram Pairs

```python
def find_anagram_pairs(words):
    """
    Return all pairs of indices (i, j) where i < j and words[i] and words[j] are anagrams.

    Example:
        find_anagram_pairs(["eat", "tea", "tan", "ate"])
        Returns: [(0, 1), (0, 3), (1, 3)]

        Explanation:
        - (0,1): "eat" and "tea" are anagrams
        - (0,3): "eat" and "ate" are anagrams
        - (1,3): "tea" and "ate" are anagrams

    Hint: Use your group_anagrams function, then generate pairs within each group.
    """
    pass
```

**Difficulty**: Easy-Medium

---

## Challenge 3: Can Form Palindrome from Anagram

```python
def can_form_palindrome(word):
    """
    Return True if any anagram of the word is a palindrome.

    Examples:
        can_form_palindrome("carrace") -> True   # "racecar" is a palindrome
        can_form_palindrome("aab") -> True       # "aba" is a palindrome
        can_form_palindrome("abc") -> False      # no palindrome possible

    Hint: For a palindrome, at most ONE character can have an odd frequency.
    """
    pass
```

**Difficulty**: Easy-Medium

---

## Challenge 4: Minimum Deletions to Make Anagram (LeetCode 1347)

```python
def min_deletions_for_anagram(s1, s2):
    """
    Return the minimum total characters to delete from s1 and s2
    to make them anagrams of each other.

    Examples:
        min_deletions_for_anagram("sea", "eat") -> 2
        # Delete 's' from "sea" and 't' from "eat" -> "ea" and "ea"

        min_deletions_for_anagram("leetcode", "coats") -> 7
        # Need to delete characters until both have same frequency

    Hint: Count character frequencies, sum the absolute differences.
    """
    pass
```

**Difficulty**: Medium

---

## Challenge 5: Find All Anagram Substrings (LeetCode 438)

```python
def find_anagram_indices(text, pattern):
    """
    Find all start indices in text where an anagram of pattern begins.

    Examples:
        find_anagram_indices("cbaebabacd", "abc") -> [0, 6]
        # text[0:3] = "cba" is anagram of "abc"
        # text[6:9] = "bac" is anagram of "abc"

        find_anagram_indices("abab", "ab") -> [0, 1, 2]
        # "ab", "ba", "ab" are all anagrams of "ab"

    Hint: Use sliding window with character frequency comparison.
    Keep a window of size len(pattern) and slide it across text.
    """
    pass
```

**Difficulty**: Medium (Important pattern for interviews!)

---

## Challenge 6: Group Anagrams - Case Insensitive, Ignore Spaces

```python
def group_anagrams_flexible(phrases):
    """
    Group anagrams ignoring case and spaces.

    Examples:
        group_anagrams_flexible(["Eleven plus two", "Twelve plus one", "cat"])
        Returns: [["Eleven plus two", "Twelve plus one"], ["cat"]]

        # "Eleven plus two" and "Twelve plus one" are anagrams!
        # Both contain the same letters when ignoring case/spaces.

    Hint: Normalize each phrase (lowercase, remove spaces) before creating key.
    """
    pass
```

**Difficulty**: Easy

---

## Challenge 7: K-Anagram Check

```python
def are_k_anagrams(word1, word2, k):
    """
    Return True if word1 can become an anagram of word2 by changing at most k characters.

    Examples:
        are_k_anagrams("anagram", "grammar", 2) -> True
        # Change 'n' to 'r' and first 'a' to 'm': "anagram" -> "grammar"

        are_k_anagrams("abc", "def", 2) -> False
        # Need to change all 3 characters

    Hint: If lengths differ, return False. Otherwise count frequency differences.
    """
    pass
```

**Difficulty**: Medium

---

## Challenge 8: Longest Anagram Subsequence

```python
def longest_anagram_subsequence(s1, s2):
    """
    Find the length of the longest subsequence that can be formed from both strings
    using the same characters (i.e., longest common anagram).

    Example:
        longest_anagram_subsequence("abcd", "bcde") -> 3
        # Common characters: 'b', 'c', 'd' - can form anagram of length 3

    Hint: For each character, take the minimum of its count in both strings.
    """
    pass
```

**Difficulty**: Easy-Medium

---

## Summary

Your core implementation is correct and demonstrates understanding of:
- Hash map grouping with `defaultdict`
- Using sorted characters as an anagram signature

Just fix the return type to match the docstring, and you'll have a complete LeetCode 49 solution.

The challenges above progress from basic anagram checks to sliding window patterns (Challenge 5), which is a crucial technique for interviews. I recommend tackling them in order!
