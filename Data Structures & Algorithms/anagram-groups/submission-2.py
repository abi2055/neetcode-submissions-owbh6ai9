class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # create a dictionary 
        results = defaultdict(list)

        for s in strs:
            count = [0] * 26 
            # the fingeprint of each word, a1, c1, t1
            for c in s:
                count[ord(c) - ord("a")] += 1
                # ord is a python function that converts a character to ascii value
                # that ascii value will map to an index in the array count
            results[tuple(count)].append(s)

        return list(results.values())