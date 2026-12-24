from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counts= Counter(nums)
        dup=[item for item, count in counts.items() if count>1]
        if len(dup)>0:
            return True
        return False