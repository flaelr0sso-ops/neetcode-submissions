class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        syn = {}
        greed = {}

        for x in s:
            if x in syn:
                syn[x] += 1
            else:
                syn[x] = 1

        for y in t:
            if y in greed:
                greed[y] += 1
            else:
                greed[y] = 1

        return syn == greed