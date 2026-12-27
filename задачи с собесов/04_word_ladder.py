from string import ascii_lowercase


class Solution:
    def ladderLength(self, beginWord, endWord, wordList):
        if beginWord == endWord:
            return 1
        unused = set(wordList)
        if endWord not in unused:
            return 0
        left, right = {beginWord}, {endWord}
        unused.discard(beginWord)
        unused.remove(endWord)
        length = 1
        while left and right:
            # Расширяем меньший из двух текущих уровней.
            if len(left) > len(right):
                left, right = right, left
            level = set()
            for word in left:
                for i, old in enumerate(word):
                    for ch in ascii_lowercase:
                        if ch == old:
                            continue
                        new = word[:i] + ch + word[i+1:]
                        if new in right:
                            return length + 1
                        if new in unused:
                            unused.remove(new)
                            level.add(new)
            left = level
            length += 1
        return 0


if __name__ == "__main__":
    words = ["hot", "dot", "dog", "lot", "log", "cog"]
    print(Solution().ladderLength("hit", "cog", words))
