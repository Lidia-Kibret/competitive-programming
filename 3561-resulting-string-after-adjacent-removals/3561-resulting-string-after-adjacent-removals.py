class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for char in s:
            if stack:
                diff = abs(ord(char) - ord(stack[-1]))

                if diff == 1 or diff == 25:
                    stack.pop()
                    continue

            stack.append(char)

        return ''.join(stack)
