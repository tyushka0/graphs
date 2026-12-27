class Solution:
    def singleNumber(self, nums):
        answer = 0
        for bit in range(32):
            count = 0
            for x in nums:
                count += (x >> bit) & 1
            if count % 3:
                answer |= 1 << bit

        # Если установлен знаковый бит, восстанавливаем отрицательное число.
        if answer >= 1 << 31:
            answer -= 1 << 32
        return answer


if __name__ == "__main__":
    print(Solution().singleNumber([2, 2, 3, 2]))
    print(Solution().singleNumber([0, 1, 0, 1, 0, 1, 99]))
