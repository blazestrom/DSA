class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        l=[0]*(len(temperatures))
        stack =[]
        
        for i in range(len(temperatures)):
            if  not stack:
                stack.append(i)
            elif temperatures[stack[-1]]< temperatures[i]:
                while stack and temperatures[stack[-1]]< temperatures[i]:

                    ind =stack.pop()
                    l[ind]=i-ind
                stack.append(i)
            else:
                stack.append(i)   

        return l           
        