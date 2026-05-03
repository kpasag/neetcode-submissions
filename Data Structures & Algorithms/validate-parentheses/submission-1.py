class Solution:
    def isValid(self, s: str) -> bool:
        parentheses = {"}": "{", ")": "(", "]": "["}
        open_parentheses = []
        for char in s:
            if char in "({[":
                open_parentheses.append(char)
            elif char in ")}]":
                if not open_parentheses:
                    return False
                elif open_parentheses.pop() != parentheses[char]:
                    return False
        if not open_parentheses:
            return True
        else:
            return False

        