from collections import deque

class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        res = deque()
        for num in arr:
            if not res or num >= res[0]:
                res.appendleft(num)
            else:
                res.append(num)
        return list(res)
