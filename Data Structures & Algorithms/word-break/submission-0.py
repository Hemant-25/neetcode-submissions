class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words=set(wordDict)
        n=len(s)
        track=[True]+[False]*n
        for i in range(1,n+1):
            track[i]=any(track[j] and s[j:i] in words for j in range(i))
        return track[n]
        