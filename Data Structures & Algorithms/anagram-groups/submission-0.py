from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result= defaultdict(list)
        for s in strs:
            char_map=[0]*26
            for char in s:
                char_map[ord(char)-ord('a')]+=1
            result[tuple(char_map)].append(s)
        return list(result.values())

        