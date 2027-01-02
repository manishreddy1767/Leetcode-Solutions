class Solution:
    def moveZeroes(self, arr: List[int]) -> None:
        n = len(arr)
        if n<2:
            return arr
        slow = 0
        fast = 0
        while slow<n and arr[slow]!=0:
            slow+=1
            fast+=1
        while fast<n:
            if arr[fast]==0:
                fast+=1
            else:
                arr[slow],arr[fast] = arr[fast],arr[slow]
                slow+=1
                fast+=1
        return arr

                
                