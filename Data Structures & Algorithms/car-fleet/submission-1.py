class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        track=defaultdict()
        n=len(position)
        for i in range(n):
            track[position[i]]=speed[i]
        track=sorted(track.items(), reverse=True)
        stack=[]
        for pos,s in track:
            time=(target-pos)/s
            stack.append(time)
            if len(stack)>=2 and stack[-2]>=stack[-1]:
                stack.pop()
        return len(stack)


