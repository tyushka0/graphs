class Solution:
    def productExceptSelf(self, nums):
        answer = [1] * len(nums)
        left = 1
        for i in range(len(nums)):
            answer[i] = left
            left *= nums[i]

        # В answer[i] уже лежит произведение всех чисел слева.
        right = 1
        for i in range(len(nums) - 1, -1, -1):
            answer[i] *= right
            right *= nums[i]
        return answer


if __name__ == "__main__":
    print(Solution().productExceptSelf([1, 2, 3, 4]))
    print(Solution().productExceptSelf([-1, 1, 0, -3, 3]))
