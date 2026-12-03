
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        toReturn = []

        for idx1 in range(len(nums) - 2):

            # Skip duplicate fixed elements
            if idx1 > 0 and nums[idx1] == nums[idx1 - 1]:
                continue

            left = idx1 + 1
            right = len(nums) - 1

            while left < right:
                num1 = nums[idx1]
                num2 = nums[left]
                num3 = nums[right]

                total = num1 + num2 + num3

                if total == 0:
                    toReturn.append([num1, num2, num3])

                    left += 1
                    right -= 1

                    # Skip duplicate left values
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    # Skip duplicate right values
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total < 0:
                    left += 1

                else:
                    right -= 1

        return toReturn

    


    # def threeSum(self, nums: List[int]) -> List[List[int]]:
    #     toReturn = []

    #     for idx1 in range(len(nums)-2):
    #         num1 = nums[idx1]
    #         for idx2 in range(idx1+1, len(nums)-1):
    #             num2 = nums[idx2]
    #             needed = -num1 - num2
    #             idx3 = idx2 + 1

    #             while idx3 < len(nums):
    #                 if nums[idx3] == needed:
    #                     toPush = sorted([num1, num2, nums[idx3]])
    #                     if toPush not in toReturn:
    #                         toReturn.append(toPush)

    #                 idx3 += 1

    #     return toReturn