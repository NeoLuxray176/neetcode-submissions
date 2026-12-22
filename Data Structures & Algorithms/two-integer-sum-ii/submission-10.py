class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0, len(numbers) - 1

        while i < j:
            s = numbers[i] + numbers[j]
            if s == target:
                return [1 + i, 1 + j]
            elif s < target:
                i += 1
            else:
                j -= 1

        return [-1, -1]