class Solution:
    def isConsecutive(self, a: str | None, b: str | None):
        if not a or not b:
            return False

        diff = abs(ord(a[0]) - ord(b[0]))
        return diff == 1 or diff == 25

    def resultingString(self, s: str) -> str:
        stack: list[str] = []

        for word in s:
            if self.isConsecutive(stack[-1] if stack else None, word):
                stack.pop()
            else:
                stack.append(word)

        return "".join(stack)


solution = Solution()

print(solution.resultingString("abc"))
print(solution.resultingString("adcb"))
print(solution.resultingString("zadb"))
