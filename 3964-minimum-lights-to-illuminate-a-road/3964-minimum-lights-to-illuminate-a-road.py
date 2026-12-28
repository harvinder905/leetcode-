class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        visible = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            if cur > 0:
                visible[i] = True

        ans = 0
        i = 0
        while i < n:
            if visible[i]:
                i += 1
            else:
                ans += 1
                # Place bulb at min(n - 1, i + 1); covers up to i + 2.
                i = i + 3

        return ans