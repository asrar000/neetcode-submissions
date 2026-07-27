class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        for i in s:
            if i in "({[":
                stack.append(i)
            else:
                if i in ")}]":
                    if(len(stack)==0):
                        return False
                    elif(i==")"):
                        close_bracket=stack.pop()
                        if(close_bracket!="("):
                            return False
                    elif(i=="}"):
                        close_bracket=stack.pop()
                        if(close_bracket!="{"):
                            return False
                    else:
                        close_bracket=stack.pop()
                        if(close_bracket!="["):
                            return False
        if(len(stack)==0):
            return True
        else:
            return False
