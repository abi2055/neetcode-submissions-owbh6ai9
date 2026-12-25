class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # naive approach is to run a 2 pointer
        # both pointers starting at index 0 of the list 
        # the right pointer would continue to travel i + 1
        # until the rightmost position is equal to the leftmost position
        # then in that case the left pointer would move + 1 position
        # we stop when right hits the end of the array
        # we keep a running max of the result 

        character_set = set()
        l = 0
        result = 0

        for i in range(len(s)):
            while s[i] in character_set:
                character_set.remove(s[l])
                l += 1
            character_set.add(s[i])
            result = max(result, i - l + 1)
        
        return result

