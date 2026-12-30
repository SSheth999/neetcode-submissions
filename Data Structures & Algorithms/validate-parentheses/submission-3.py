class Solution:
    def isValid(self, s: str) -> bool:
        hashmap = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        st = []

        for c in s:
            # Opening bracket
            if c in hashmap.values():
                st.append(c)

            # Closing bracket
            elif c in hashmap:
                if not st or st.pop() != hashmap[c]:
                    return False

        return not st