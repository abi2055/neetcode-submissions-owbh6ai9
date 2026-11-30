class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSubarray = nums[0]
        current_max = 0

        for n in nums:
            if current_max < 0:
                current_max = 0
            current_max += n
            maxSubarray = max(maxSubarray, current_max)

        return maxSubarray
            # trace [1, -4, 5, 3, -2]:
            # 1)
            # maxsub = 1
            # curr = 0
            # n = 1
            # curr = 1
            # maxsub = 1
            # 2)
            # maxsub = 1
            # curr = 1
            # n = -4
            # curr = -3
            # maxsub = 1
            # 3)
            # maxsub = 1
            # curr = -3
            # n = 5
            # curr = 5
            # maxsubarray = 5
            # 4)
            # maxsub = 5
            # curr = 5
            # n = 3
            # curr = 8
            # maxsubarray = 8
            # 5)
            # maxsub = 8
            # curr = 8
            # n = -2
            # curr = 6
            # maxsubarray = 8
            # return 8
            
