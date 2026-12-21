class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        setNum = set(nums)
        longest = 0
        for i in setNum:
            # checks if the curr number is the start of the sequence
            if (i-1) not in setNum:
                length = 0
                # sequence length counter
                while (i + length) in setNum:
                    length += 1
                longest = max(longest,length)

        return longest