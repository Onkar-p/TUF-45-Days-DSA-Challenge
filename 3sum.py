class solution(object):
    def threesum(self,nums):
        n = len(nums)

        for i in range(n):
            for j in range(i+1,n):
                for k in range(j+1,n):
                    if nums[i]+nums[j]+nums[k] == 0:
                        print(nums[i],"",nums[j],"",nums[k])

nums = [-1,0,1,2,-1,-4] 
s1 = solution()
s1.threesum(nums)