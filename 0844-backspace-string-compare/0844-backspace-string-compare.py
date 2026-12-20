class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        st1 = []
        st2 = []
        for i in s:
            if not st1 and i=='#':
                continue
            else:
                if i!="#":
                    st1.append(i)
                else:
                    st1.pop()
        for i in t:
            if not st2 and i=='#':
                continue
            else:
                if i!="#":
                    st2.append(i)
                else:
                    st2.pop()
        return "".join(st1)=="".join(st2)
        
        