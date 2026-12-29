class Solution(object):
    def findErrorNums(self, nums):
        n = len(nums)
        arr=[]
        x = sum(nums)
        dup = set(nums)
        y = sum(dup)
        ext = x-y
        s = n*(n+1)//2
        miss = s-y
        arr.append(ext)
        arr.append(miss)
        return arr