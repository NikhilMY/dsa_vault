class Solution(object):
    def buildArray(self, target, n):
        ops = []
        curr = 1

        for x in target:
            while curr < x:
                ops.append("Push")
                ops.append("Pop")
                curr += 1

            ops.append("Push")
            curr += 1

        return ops
        