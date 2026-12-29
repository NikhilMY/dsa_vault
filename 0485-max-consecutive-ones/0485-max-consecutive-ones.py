class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        current=0
        best=0
        for i in range(len(nums)):
            if nums[i]==1:
                current+=1
                best=max(best, current)
            else:
                current=0
        return best
        