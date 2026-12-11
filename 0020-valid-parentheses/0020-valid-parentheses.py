class Solution(object):
    def isValid(self, s):
        st = []
        if s[0] in '])}' or s[-1] in '{[(':
            return False 
        for i in range(len(s)):
            if s[i] in '{[(':
                st.append(s[i])
            else:
                if s[i]=='}' and len(st)>0 and st[-1]=='{':
                    st.pop()
                elif s[i]==')' and len(st)>0 and st[-1]=='(':
                    st.pop()
                elif s[i]==']' and len(st)>0 and st[-1]=='[':
                    st.pop()
                else:
                    st.append(s[i])
        return len(st)==0 
                