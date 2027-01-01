class Solution:
    def maxSubArray(self, nums):

        max_sum = nums[0]
        current_sum = 0

        for i in range(len(nums)):

            current_sum += nums[i]

            if current_sum > max_sum:
                max_sum = current_sum

            if current_sum < 0:
                current_sum = 0

        return max_sum


arr = [5, 4, -1, 7, 8]

s1 = Solution()
print(s1.maxSubArray(arr))