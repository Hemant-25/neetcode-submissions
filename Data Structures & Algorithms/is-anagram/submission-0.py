class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        char_map={}
        for st in s:
            char_map[st]=char_map.get(st,0)+1
        for st in t:
            if st not in char_map or char_map[st]==0:
                return False
            char_map[st]-=1
        return True
         
        