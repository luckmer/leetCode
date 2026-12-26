class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = set()
        response = []

        for bulb in bulbs:
            if bulb in on:
                on.remove(bulb)
                response.remove(bulb)
            else:
                on.add(bulb)
                response.append(bulb)

        return sorted(response)


solution = Solution()

print(solution.toggleLightBulbs([10, 30, 20, 10]))
print(solution.toggleLightBulbs([100, 100]))
print(solution.toggleLightBulbs([1, 1, 1]))
print(
    solution.toggleLightBulbs(
        [98, 54, 6, 34, 66, 63, 52, 39, 62, 46, 75, 28, 65, 18, 37]
    )
)
