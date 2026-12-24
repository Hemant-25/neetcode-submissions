from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result= defaultdict(list)
        for s in strs:
            st=tuple(sorted(s))
            result[st].append(s)
        return list(result.values())

        