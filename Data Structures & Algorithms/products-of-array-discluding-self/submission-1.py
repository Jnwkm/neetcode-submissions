class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        resultArr = [1] * len(nums)
        # [1,1,1,1]

        # prefix part
        # [1,1,2,8]
        prefix = 1
        for i in range(len(nums)):
            resultArr[i] = prefix
            prefix *= nums[i]
        
        # postfix part
        postfix = 1
        endIndex = len(nums) - 1
        while endIndex >= 0:
            resultArr[endIndex] *= postfix
            postfix *= nums[endIndex]
            endIndex -= 1
        return resultArr