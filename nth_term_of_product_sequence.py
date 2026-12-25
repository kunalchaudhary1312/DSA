class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        MOD = 10**9 + 7
        k = len(arr)

        if n < k:
            return arr[n] % MOD

        window_prod = 1
        for num in arr:
            window_prod = (window_prod * num) % MOD

        seq = [x % MOD for x in arr]
        seq.append(window_prod)

        for i in range(k + 1, n + 1):
            prev = seq[i - 1]
            removed = seq[i - k - 1]
            inv_removed = pow(removed, MOD - 2, MOD)
            current = (prev * prev) % MOD
            current = (current * inv_removed) % MOD
            seq.append(current)

        return seq[n]
