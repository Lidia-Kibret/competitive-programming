class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)

        if n > m:
            return False

        left = [-1] * (n + 1)
        left[0] = 0

        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                break

            left[i + 1] = j + 1
            j += 1

        if left[n] != -1:
            return True

        right = [m + 1] * (n + 1)
        right[n] = m

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        for i in range(n):
            if left[i] != -1 and right[i + 1] != m + 1:
                if left[i] < right[i + 1]:
                    return True

        return False
