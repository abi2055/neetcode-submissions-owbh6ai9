class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # reiterate the problem
        # given an array of nums with each index representing a jump distance
        # starting from index 0, following the distances, check to see if we get to the last index and in that case output true

        # greedy approach

        goal = len(nums) - 1

        for i in range(len(nums) - 1, -1, -1):
            if i + nums[i] >= goal:
                goal = i

        if goal == 0:
            return True
        else:
            return False
        
