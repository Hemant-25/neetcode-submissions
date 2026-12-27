class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()            # indices; their values are decreasing front → back
        res = []

        for right, x in enumerate(nums):
            # 1. Drop smaller numbers from the back: they can never be the max now
            while dq and nums[dq[-1]] < x:
                dq.pop()
            dq.append(right)

            # 2. Drop the front if it has slid out of the window
            if dq[0] <= right - k:
                dq.popleft()

            # 3. Once the window is full, the front is the max
            if right >= k - 1:
                res.append(nums[dq[0]])

        return res

        # Time: O(n) - each index added once, removed at most once
        # Space: O(k) - the deque holds at most k indices