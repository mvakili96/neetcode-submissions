class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [[0,heights[0]]]
        max_rec = heights[0]

        for i in range(1,len(heights)):
            if heights[i] > stack[-1][1]:
                stack.append([i,heights[i]])

            else:
                while stack and heights[i] <= stack[-1][1]:
                    max_rec = max(max_rec,stack[-1][1]*(i-stack[-1][0]))
                    index_this = stack[-1][0]
                    stack.pop()
                stack.append([index_this,heights[i]])

        print(stack)
        for item in stack:
            width_this = len(heights) - item[0]
            max_rec = max(max_rec,width_this*item[1])
        return max_rec                




        