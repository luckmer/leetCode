class Solution:
    def trafficSignal(self, timer: int) -> str:

        if not timer:
            return "Green"

        if timer == 30:
            return "Orange"

        if timer > 30 and timer <= 90:
            return "Red"

        return "Invalid"


solution = Solution()


print(solution.trafficSignal(60))
print(solution.trafficSignal(5))
print(solution.trafficSignal(30))
print(solution.trafficSignal(0))
