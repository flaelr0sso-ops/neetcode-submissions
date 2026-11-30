class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        syn = {}

        for x in nums:
            if x in syn:
                syn[x] += 1
            else:
                syn[x] = 1

        for x in syn:
            if syn[x] > 1:
                return True

        return False