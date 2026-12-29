class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
       if len(nums1)>len(nums2): nums1, nums2 = nums2, nums1
       l,r,half=0, len(nums1), (len(nums1)+len(nums2)+1)//2
       while l<=r:
        cut1=(l+r)//2
        cut2=half-cut1
        l1=nums1[cut1-1] if cut1 else float("-inf")
        r1=nums1[cut1] if cut1<len(nums1) else float("inf")
        l2=nums2[cut2-1] if cut2 else float("-inf")
        r2=nums2[cut2] if cut2<len(nums2) else float("inf")
        if l1<=r2 and l2<=r1: return float(max(l1,l2)) if (len(nums1)+len(nums2))%2 else float((max(l1,l2)+min(r1,r2))/2)
        l,r=(l, cut1-1) if l1>r2 else (cut1+1, r)

        