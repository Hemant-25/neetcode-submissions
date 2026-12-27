class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t)>len(s):
            return ""
        l=0
        ans=float('inf')
        char_map=Counter(t)
        window={}
        have,need=0,len(char_map)
        index=-1
        for r in range(len(s)):
            c=s[r]
            window[c]=window.get(c,0)+1
            if c in char_map and window[c]==char_map[c]:
                have+=1
            while have==need:
                if (r-l+1)<ans:
                    index=l
                    ans=(r-l+1)
                left=s[l]
                window[left]-=1
                if s[l] in char_map and window[left]<char_map[left]:
                    have-=1
                l+=1
        return "" if index==-1 else s[index:index+ans] 
                
                    


        
        
        