class Solution(object):
    def maxArea(self, height):
        leftpos = 0
        rightpos = len(height) -1
        maxarea = 0

        while leftpos < rightpos:

            area = min(height[leftpos], height[rightpos])* (rightpos -leftpos)
            
            if maxarea < area:
                maxarea = area
            if height[leftpos] < height[rightpos]:
                leftpos += 1
            else:
                rightpos -= 1

        return maxarea

       

        





        
        