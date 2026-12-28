class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l=0
        n=len(matrix[0])
        m=len(matrix)
        r=(m*n)-1
        while l<=r:
            mid= l+ (r-l)//2
            i,s=divmod(mid,n)
            val=matrix[i][s]
            if val==target:
                return True
            elif val>target:
                r=mid-1
            else:
                l=mid+1
        return False

        