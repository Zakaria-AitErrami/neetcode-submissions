class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = dict()
        # key -> num
        # values -> frequency
        res = []
        for num in nums:
            freq[num] = freq.get(num,0) + 1

        for nbr, fre in freq.items():
            res.append([fre,nbr])
        
        res.sort(reverse=True)
        # second items
        return [c[1] for c in res[:k]]