class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        
        pattern_to_word = {}
        word_to_pattern = {}
        words = s.split()

        if len(words) != len(pattern):
            return False

        for i in range(len(pattern)):

            p = pattern[i]
            word = words[i]

            if p in pattern_to_word or word in word_to_pattern:
                if word_to_pattern.get(word) != p:
                    return False
            else:
                pattern_to_word[p] = word
                word_to_pattern[word] = p

        return True
            