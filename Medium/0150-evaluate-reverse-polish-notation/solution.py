class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        s=""
        for i in tokens:
            if i=='+':
                a=stack.pop()
                b=stack.pop()
                stack.append(int(a)+int(b))
            elif i=='*':
                a=stack.pop()
                b=stack.pop()
                stack.append(int(a)*int(b))
            elif i=='-':
                a=stack.pop()
                b=stack.pop()
                stack.append(int(b)-int(a))
            elif i=='/':
                a=stack.pop()
                b=stack.pop()
                stack.append(int(b)/int(a))
            else:
                stack.append(i)
        s=stack.pop()
        return int(s)
