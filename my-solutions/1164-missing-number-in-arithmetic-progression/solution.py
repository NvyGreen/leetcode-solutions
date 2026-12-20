class Solution:
    def missingNumber(self, arr: list[int]) -> int:
        if arr[0] > arr[1]:
            arr.reverse()
        
        diff = arr[1] - arr[0]
        for i in range (2, len(arr)):
            currDiff = arr[i] - arr[i - 1]
            if currDiff > diff:
                return (arr[i] + arr[i - 1]) // 2
        
        return (arr[1] + arr[0]) // 2
