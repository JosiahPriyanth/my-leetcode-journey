# LeetCode 11: Container With Most Water

## The Problem at a Glance
* **Language(s):** Python 
* **Difficulty:** Medium
* **Core Concept:** Two-Pointer Technique

---

## Documenting my Attempts & Mistakes
I initially implemented a two-pointer approach, but my pointer movement logic was flawed. I attempted to move the pointers based on Area, rather than the pointers themselves

### My Original Python Code:
```python
class Solution(object):
    def maxArea(self, height):
        leftpos = 0
        rightpos = len(height) -1
        maxarea = 0

        while leftpos < rightpos:

            area = min(height[leftpos], height[rightpos])* (rightpos -leftpos)
            
            # where I went wrong
            if maxarea == area:
                return maxarea
            if maxarea < area:
                maxarea = area
                leftpos +=1
            if maxarea > area:
                rightpos-=1
        return maxarea

       

        





        
        
