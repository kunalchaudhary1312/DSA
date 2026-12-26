class Solution:
    def minDeques(self, arr: list[int]) -> int:
        n = len(arr)
        if n == 0:
            return 0

        pairs = sorted((val, idx) for idx, val in enumerate(arr))
        deques = 1
        increasing = False

        for i in range(1, n):
            curr_idx = pairs[i][1]
            prev_idx = pairs[i - 1][1]
            if curr_idx > prev_idx:
                increasing = True
            elif increasing:
                deques += 1
                increasing = False

        return deques
