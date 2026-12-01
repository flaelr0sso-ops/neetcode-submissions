class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        syn = []
        for x in range(len(nums)):
            for y in range(x+1,len(nums)):
                need = target - nums[x]
                if nums[y] == need:
                    syn.append(x)
                    syn.append(y)
                    return syn
                    break
        