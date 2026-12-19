class Solution:
    def getMinDiff(self, arr: list[int], k: int) -> int:
        n = len(arr)
        if n == 1:
            return 0

        arr.sort()
        ans = arr[n - 1] - arr[0]

        smallest = arr[0] + k
        largest = arr[n - 1] - k

        for i in range(n - 1):
            if arr[i + 1] < k:
                continue
            min_h = min(smallest, arr[i + 1] - k)
            max_h = max(largest, arr[i] + k)
            ans = min(ans, max_h - min_h)

        return ans
