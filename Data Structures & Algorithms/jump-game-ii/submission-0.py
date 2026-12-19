class Solution:
    def jump(self, nums: List[int]) -> int:
        # jump game 2 is different in the sense that it 
        # asks you to return the min number of jumps
        # rather than true or false 

        jumps = 0
        farthest = 0
        cur_reach = 0

        for i in range(len(nums) - 1):
            farthest = max(farthest, nums[i] + i)
            # nums[i] + i because thats where the landing would be 
            if i == cur_reach:
                jumps += 1
                cur_reach = farthest
        
        return jumps

