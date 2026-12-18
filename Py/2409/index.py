class Solution:
    def __init__(self):
        self.days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        self.prefix = [0]

        for day in self.days:
            self.prefix.append(self.prefix[-1] + day)

    def toDay(self, date: str) -> int:
        month = int(date[0:2])
        day = int(date[3:5])

        return self.prefix[month - 1] + day

    def countDaysTogether(
        self, arriveAlice: str, leaveAlice: str, arriveBob: str, leaveBob: str
    ) -> int:
        start = max(self.toDay(arriveAlice), self.toDay(arriveBob))
        end = min(self.toDay(leaveAlice), self.toDay(leaveBob))

        return max(0, end - start + 1)


solution = Solution()

print(solution.countDaysTogether("08-15", "08-18", "08-16", "08-19"))
print(solution.countDaysTogether("10-01", "10-31", "11-01", "12-31"))
