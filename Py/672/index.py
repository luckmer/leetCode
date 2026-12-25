class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if not n:
            return 0

        if not presses:
            return 1

        if n == 1:
            return 2

        if n == 2 and presses == 1:
            return 3

        if (n == 2 and presses > 1) or presses == 1:
            return 4

        if presses == 2:
            return 7

        return 8


solution = Solution()


print(solution.flipLights(1, 1))
print(solution.flipLights(2, 1))
print(solution.flipLights(3, 1))
