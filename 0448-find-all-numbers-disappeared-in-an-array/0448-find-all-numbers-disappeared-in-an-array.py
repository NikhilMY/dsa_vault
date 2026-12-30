class Solution(object):
    def findDisappearedNumbers(self, nums):
        num_set = set(nums)
        miss = []
        for x in range(1, len(nums) + 1):
            if x not in num_set:
                miss.append(x)
        return miss


        