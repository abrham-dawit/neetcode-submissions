class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        n_s = {}
        n_t = {}

        for i in range(len(s)):
            n_s[s[i]] = 1 + n_s.get(s[i], 0)
            n_t[t[i]] = 1 + n_t.get(t[i], 0)
        return n_s == n_t