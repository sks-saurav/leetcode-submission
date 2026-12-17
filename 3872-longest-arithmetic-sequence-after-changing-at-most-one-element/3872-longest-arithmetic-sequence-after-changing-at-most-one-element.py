class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n

        rdiff = [float('inf')] * n
        for i in range(n - 2, -1, -1):
            rdiff[i] = nums[i] - nums[i + 1]

        rlen = [2] * n
        rlen[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if rdiff[i] == rdiff[i + 1]:
                rlen[i] = rlen[i + 1] + 1

        max_len = max(rlen)
        max_len = max(max_len, 1 + rlen[1])  # Replace index 0

        # Replace index 1
        max_len = max(max_len, 1 + rlen[2])
        if nums[0] - nums[2] == 2 * rdiff[2]:
            max_len = max(max_len, 2 + rlen[2])

        llen = 2
        ldiff = nums[0] - nums[1]

        for i in range(2, n - 1):
            max_len = max(max_len, llen + 1, 1 + rlen[i + 1])

            gap = nums[i - 1] - nums[i + 1]
            if gap == 2 * ldiff:
                if ldiff == rdiff[i + 1]:
                    max_len = max(max_len, llen + 1 + rlen[i + 1])
                else:
                    max_len = max(max_len, llen + 2)
            
            if gap == 2 * rdiff[i + 1]:
                max_len = max(max_len, 2 + rlen[i + 1])

            if ldiff == (nums[i - 1] - nums[i]):
                llen += 1
            else:
                llen = 2
                ldiff = nums[i - 1] - nums[i]

        max_len = max(max_len, 1 + llen)

        return max_len