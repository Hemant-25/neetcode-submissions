class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts={}
        freq=0
        best=0
        l=0
        for i,ch in enumerate(s):
            counts[ch]=counts.get(ch,0)+1
            freq=max(freq, counts[ch])
            while (i-l+1)-freq > k:
                counts[s[l]]-=1
                l+=1
            best=max(best,i-l+1)
        return best

                
        
        
        