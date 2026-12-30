class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        result = [0]*n 
        stack = [n-1]

        for i in range(n-2, -1, -1):
            while stack and temperatures[i] >= temperatures[stack[-1]]:
                stack.pop()
            stack.append(i)
            if len(stack) > 1:
                result[i] = stack[-2] - stack[-1]
        return result