class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1 = 0 # -2 index
        rob2 = 0 # -1 index

        for n in nums:
            # 1, 2, 3, 1
            temp = max(rob1 + n, rob2)
            rob1 = rob2
            rob2 = temp
        return rob2