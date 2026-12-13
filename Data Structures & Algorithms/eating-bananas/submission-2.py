class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l , r = 1, max(piles)
        res = r
        while l <=r:
            speed = l + ((r-l)//2)
            totalTime =0
            for pile in piles:
                totalTime += math.ceil(pile/speed)
            
            if totalTime <= h:
                res = speed
                r = speed -1
            else:
                l = speed +1
        return res
            
       