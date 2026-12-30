class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        cards = defaultdict(int)

        for card in hand:
            cards[card] += 1
        
        hand.sort()

        for start in hand:
            if cards[start] == 0:
                continue

            for card in range(start, start + groupSize):
                # basically the offset 
                if cards[card] == 0:
                    return False
                cards[card] -= 1
        
        return True

            


            





