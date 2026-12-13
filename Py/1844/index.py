class Solution:
    @staticmethod
    def shift(char, num):
        return chr(ord(char[0]) + int(num))

    def replaceDigits(self, s: str) -> str:
        ans = ""

        for i in range(len(s)):
            ans += i & 1 and self.shift(s[i - 1], s[i]) or s[i]

        return ans


solution = Solution()


print(solution.replaceDigits("a1c1e1"))
print(solution.replaceDigits("a1b2c3d4e"))
