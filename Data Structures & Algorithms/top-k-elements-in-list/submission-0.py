from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts= Counter(nums)
        buk=[[] for i in range(len(nums)+1)]
        for num, freq in counts.items():
            buk[freq].append(num)
        result=[]
        for i in range(len(buk)-1,0,-1):
            for num in buk[i]:
                result.append(num)
                if len(result)==k:
                    return result
                


            