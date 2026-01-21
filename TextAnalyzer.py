# Example 1: Word Frequency Analyzer
from collections import Counter, defaultdict
import heapq

class TextAnalyzer:
    """
    Analyze text for word patterns.
    
    Methods:
    - add_text(text): Add words from text (split on whitespace, lowercase)
    - top_n_words(n): Return list of (word, count) for n most common words
    - words_with_count(count): Return set of words appearing exactly count times
    - words_by_length(): Return dict mapping length -> list of words of that length
    """
    
    def __init__(self):
        self.corpus = []
    
    def add_text(self, text):
        self.corpus.extend(text.lower().split(' '))
    
    def top_n_words(self, n):
        counts = Counter(self.corpus)

        # heap to get max
        nlarge = heapq.nlargest(n, counts.items(), key= lambda item: item[1])

        return nlarge

    def words_with_count(self, count):
        words = []
        for k,v in Counter(self.corpus).items():
            if v == count:
                words.append(k)
        return words
    
    def words_by_length(self):
        word_len = defaultdict(list)
        for word in self.corpus:
            word_len[len(word)].append(word)
        
        return word_len







if __name__ == '__main__':
    # Test yourself:
    ta = TextAnalyzer()
    ta.add_text("the cat and the dog and the bird")
    print(ta.top_n_words(2))  # [('the', 3), ('and', 2)]
    print(ta.words_with_count(1))  # {'cat', 'dog', 'bird'}
    print(ta.words_by_length())  # {3: ['the', 'cat', 'and', 'dog'], 4: ['bird']}