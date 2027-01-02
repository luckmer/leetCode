class Solution:
    def secondHighest(self, s: str) -> int:
        output = {int(c) for c in s if c.isdecimal()}

        return sorted(output, reverse=True)[1] if len(output) > 1 else -1
