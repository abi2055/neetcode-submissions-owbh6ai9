class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # there are n number of gas pumps each containing x amount of gas, a corresponding 
        # array called cost exists of size n that tells us the amount of gas it takes 
        # to get to the next gas station in order
        # if the car can make a full clockwise circle, return what starting pump 
        # would allow for a succesful rotation

        if sum(gas) < sum(cost):
            return -1 
        # in this case reaching every station is just not possible

        tank = 0 # current gas amount
        start = 0 # would be the starting point
        
        for i in range(len(gas)):
            tank += gas[i] - cost[i]
            if tank < 0:
                tank = 0
                start = i + 1

        return start

