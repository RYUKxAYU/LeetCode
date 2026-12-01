import math
class Solution:
    
    
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def count_ugly(x: int, a: int, b: int, c: int) -> int:
            ab = math.lcm(a, b)
            bc = math.lcm(b, c)
            ac = math.lcm(a, c)
            abc = math.lcm(ab, c)
            return ((x // a)+ (x // b)+ (x // c)- (x // ab)- (x // bc)- (x // ac)+ (x // abc))
        low = 1
        high = 2 * 10**9
        while low < high:
            mid = low + (high - low) // 2
            count = count_ugly(mid, a, b, c)
            if count >= n:
                high = mid
            else:
                low = mid + 1
        return low
