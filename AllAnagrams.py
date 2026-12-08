from collections import Counter

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:

        # If p is longer than s, there cannot be any matching substring.
        if len(p) > len(s):
            return []

        p_count = Counter(p)
        window_count = Counter(s[:len(p)])

        result = []

        # Check the first window before moving through the string.
        if window_count == p_count:
            result.append(0)

        # Move the window one character at a time.
        for right in range(len(p), len(s)):

            # Add the new character entering the window.
            window_count[s[right]] += 1

            # Remove the character that is leaving the window.
            left_char = s[right - len(p)]
            window_count[left_char] -= 1

            # Remove zero counts so both frequency maps can match.
            if window_count[left_char] == 0:
                del window_count[left_char]

            # If both frequency maps match, we found an anagram.
            if window_count == p_count:
                result.append(right - len(p) + 1)

        return result


# Time Complexity: O(n + m), where n = len(s) and m = len(p).
# Counter creation takes O(m), and each window update is O(1) average;
# comparing the two counters takes O(26) because only lowercase letters are used.
#
# Space Complexity: O(1) because the frequency maps can contain
# at most 26 lowercase English letters.