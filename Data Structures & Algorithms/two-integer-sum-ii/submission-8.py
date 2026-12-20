class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        d = {}

        for num, i in enumerate(numbers):
            if num in d:
                return [d[num], num]
            else:
                d[target - num] = num

        return [-1, -1]