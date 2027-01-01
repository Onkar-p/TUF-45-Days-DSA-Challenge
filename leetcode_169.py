class Solution:
    def majorityElement(self, nums):

        n = len(nums)
        visited = [False] * n

        for i in range(n):

            if visited[i]:
                continue

            count = 1

            for j in range(i + 1, n):

                if nums[i] == nums[j]:
                    visited[j] = True
                    count += 1

            if count > n // 2:
                return nums[i]


nums = [7, 0, 0, 1, 7, 7, 2, 7, 7]

s1 = Solution()
print(s1.majorityElement(nums))