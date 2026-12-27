class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        track={')': '(', '}': '{', ']': '['}
        for char in s:
            if char not in track:
                stack.append(char)
            else:
                if stack and stack[-1]== track[char]:
                    stack.pop()
                else:
                    return False
        return len(stack)==0
        
            
        

        