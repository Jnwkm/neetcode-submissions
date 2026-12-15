class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        longest = 0
        for x in numsSet:
            if x - 1 not in numsSet:
                currLen = 1
                curr = x
                while curr + 1 in numsSet:
                    currLen += 1
                    curr += 1
                longest = max(longest, currLen)
        return longest