class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # Create a result array filled with 1s
        res = [1] * len(nums)

        # Calculate products from the left
        prefix = 1

        for i in range(len(nums)):

            # Store the product before the current number
            res[i] = prefix

            # Include current number for the next iteration
            prefix *= nums[i]

        # Calculate products from the right
        postfix = 1

        for i in range(len(nums) - 1, -1, -1):

            # Multiply left product by right product
            res[i] *= postfix

            # Include current number for the next iteration
            postfix *= nums[i]

        return res