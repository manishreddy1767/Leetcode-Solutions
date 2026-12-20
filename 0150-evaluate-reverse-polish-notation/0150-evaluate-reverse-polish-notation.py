class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for i in tokens:
            if i in "+-*/":
                sec = st.pop()
                fir = st.pop()
                if i=='+':
                    st.append(fir+sec)
                elif i=='-':
                    st.append(fir-sec)
                elif i=='*':
                    st.append(fir*sec)
                else:
                    st.append(int(fir/sec))
            else:
                st.append(int(i))
        return st[-1]