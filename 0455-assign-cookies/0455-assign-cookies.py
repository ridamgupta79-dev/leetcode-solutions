class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:

        n1 = len(g)
        g.sort()
        n2 = len(s)
        s.sort()
        left = 0
        right = 0
        count = 0

        while left < n1 and right < n2 :
            if g[left] <= s[right] :
                count += 1
                left += 1
            right += 1

        return count

