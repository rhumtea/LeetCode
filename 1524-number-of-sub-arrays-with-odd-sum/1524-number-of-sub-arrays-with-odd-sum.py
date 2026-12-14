class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        arr = [0] + arr 
        n = len(arr)
        pre = [0] * n
        for i in range(1, n):
            pre[i] = arr[i] + pre[i-1]
        
        cnt = {}
        cnt[0] = 1
        res = 0
        for r in range(1, n):
            if pre[r]%2 in cnt: res += cnt[pre[r]%2]
            if pre[r]%2 in cnt: cnt[pre[r]%2] += 1
            else: cnt[pre[r]%2] = 1
        total = ((n-1) * n) // 2
        return (total - res)%(10**9+7)