class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        flat = [item for sublist in edges for item in sublist]

        obj: dict[str, int] = {}

        for val in flat:
            obj[str(val)] = obj.get(str(val), 0) + 1

        top = 0
        key = 0

        for el in obj.items():
            [index, val] = el

            if val > top:
                top = val
                key = index

        return int(key)


solution = Solution()


print(solution.findCenter([[1, 2], [2, 3], [4, 2]]))
