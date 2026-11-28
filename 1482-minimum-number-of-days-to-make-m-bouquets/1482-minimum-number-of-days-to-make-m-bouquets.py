class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        if m * k > len(bloomDay):
            return -1

        def canDay(day: int) -> bool:
            bou = 0
            adj = 0
            for d in bloomDay:
                if d <= day:
                    adj += 1
                    if adj == k:
                        bou += 1
                        adj = 0
                        if bou == m:
                            return True
                else:
                    adj = 0

            return False

        low = min(bloomDay)
        high = max(bloomDay)
        ans = -1
        while low <= high:
            mid = low + (high-low) // 2
            if canDay(mid):
                ans = mid
                high=mid - 1
            else:
                low = mid + 1
        return ans
