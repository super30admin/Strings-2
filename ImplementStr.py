class Solution:
    def strStr(self, haystack: str, needle: str) -> int:

        # An empty needle is considered a match at index 0.
        if needle == "":
            return 0

        # Check every position where the needle can fit.
        for i in range(len(haystack) - len(needle) + 1):

            # Take a substring of the same length as needle.
            if haystack[i:i + len(needle)] == needle:
                return i

        # If no matching substring is found, return -1.
        return -1


# Time Complexity: O(n * m), where n is the length of haystack
# and m is the length of needle. Each position may require comparing m characters.
#
# Space Complexity: O(m) because slicing creates a temporary substring.