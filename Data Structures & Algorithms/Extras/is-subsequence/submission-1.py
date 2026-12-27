# LC 392 · Is Subsequence
# -----------------------------------------------------------------------------
# Problem: Return True if s can be made from t by deleting some (or no)
#          characters without changing the order of the rest.
#
# Idea:    Walk through t once with i pointing at the next character of s still
#          to be found. Every time t has it, move i forward. If i reaches the
#          end of s, every character was found in order.
#
# Time:  O(len(t))   one pass over t
# Space: O(1)        only the pointer i
# -----------------------------------------------------------------------------
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i = 0                                   # next character of s to find
        for j in range(len(t)):
            if i < len(s) and s[i] == t[j]:     # i < len(s): s may already be done
                i += 1
        return i == len(s)                      # True for an empty s too
