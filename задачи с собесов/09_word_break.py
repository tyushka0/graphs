class Solution:
    def wordBreak(self, s, wordDict):
        words = set(wordDict)
        limit = max(map(len, words), default=0)
        # dp[i] показывает, можно ли разбить первые i символов.
        dp = [False] * (len(s) + 1)
        dp[0] = True
        for i in range(1, len(s) + 1):
            for j in range(max(0, i - limit), i):
                if dp[j] and s[j:i] in words:
                    dp[i] = True
                    break
        return dp[-1]


if __name__ == "__main__":
    s = Solution()
    print(s.wordBreak("leetcode", ["leet", "code"]))
    print(s.wordBreak("applepenapple", ["apple", "pen"]))
    print(s.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]))
