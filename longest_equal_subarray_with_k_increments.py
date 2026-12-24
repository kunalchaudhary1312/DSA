from collections import deque

class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        dq = deque()
        left = 0
        window_sum = 0
        max_len = 0

        for right, val in enumerate(arr):
            window_sum += val
            while dq and arr[dq[-1]] <= val:
                dq.pop()
            dq.append(right)

            while arr[dq[0]] * (right - left + 1) - window_sum > k:
                window_sum -= arr[left]
                if dq[0] == left:
                    dq.popleft()
                left += 1

            max_len = max(max_len, right - left + 1)

        return max_len
