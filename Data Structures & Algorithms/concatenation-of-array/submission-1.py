class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        syn = []
        for x in range(2):
            for O in nums:
                syn.append(O)
        return syn
        