class Solution:
    def isPalindrome(self, s: str) -> bool:
        trim=''
        for st in s:
            if st.isalnum():
                trim+=st.lower()
        left=0
        right=len(trim)-1
        while left<right:
            if trim[left]!=trim[right]:
                return False
            left+=1
            right-=1
        return True
                
