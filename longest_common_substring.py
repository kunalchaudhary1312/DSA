class Solution:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        n, m = len(s1), len(s2)
        if n == 0 or m == 0:
            return 0
        if n < m:
            s1, s2 = s2, s1
            n, m = m, n
        dp = [0] * (m + 1)
        ans = 0
        for i in range(1, n + 1):
            prev = 0
            c1 = s1[i - 1]
            for j in range(1, m + 1):
                temp = dp[j]
                if c1 == s2[j - 1]:
                    dp[j] = prev + 1
                    if dp[j] > ans:
                        ans = dp[j]
                else:
                    dp[j] = 0
                prev = temp
        return ans
