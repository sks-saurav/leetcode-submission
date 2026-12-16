class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        rlen = [1] * n
        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                rlen[i] += rlen[i+1]

        max_len = max(rlen)
        max_len = max(max_len, 1 + rlen[1])

        llen = 1

        for i in range(1, n-1):
            max_len = max(max_len, llen+1, 1+rlen[i])

            if nums[i-1] <= nums[i+1]:
                curr_len = llen + 1 + rlen[i+1]
                max_len = max(max_len, curr_len)

            if nums[i-1] <= nums[i]:
                llen += 1
            else:
                llen = 1
        
        max_len = max(max_len, 1 + llen)
        
        return max_len