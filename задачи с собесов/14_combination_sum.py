class Solution:
    def combinationSum(self, candidates, target):
        numbers = sorted(candidates)
        result = []
        path = []

        def search(start, remaining):
            if remaining == 0:
                result.append(path.copy())
                return
            for i in range(start, len(numbers)):
                x = numbers[i]
                if x > remaining:
                    break
                path.append(x)
                # Можно повторить x, но нельзя вернуться к меньшим числам.
                search(i, remaining - x)
                path.pop()

        search(0, target)
        return result


if __name__ == "__main__":
    print(Solution().combinationSum([2, 3, 6, 7], 7))
