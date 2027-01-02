class Solution:
    def removeDuplicates(self, arr: List[int]) -> int:
        n = len(arr)
        slow = 0
        fast = 1
        while slow<n and fast<n:
            if arr[slow]==arr[fast]:
                fast+=1
            else:
                slow+=1
                arr[slow]=arr[fast]
        return slow+1
                