class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        orig = [presum[0]]
        for i in range(1, len(presum)):
            orig.append(presum[i] - presum[i - 1])
        return orig
