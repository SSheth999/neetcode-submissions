class Solution:

  def isValid(self, s: str) -> bool:
    matching: dict = {
        "(": ")",  # 1. Added comma
        "[": "]",  # 1. Added comma
        "{": "}",
    }
    stack = []
    for char in s:
      if char in matching.keys():
        stack.append(char)  # 2. Passed char into append()
      elif char in matching.values():  # 4. Changed to elif
        if stack and matching[stack[-1]] == char:
          stack.pop()
        else:
          return False

    return not stack  # 3. True only if stack is completely empty
