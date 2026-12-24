class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = dict()
        # key: nbr
        # value: count (frequency; nbr of occurences)

        # loop through the key, val of the dict and build array
            # each item [[freq, nbr]]
        
        for num in nums:
            freq[num] = freq.get(num,0) + 1
        res = list()
        for nbr, val in freq.items():
            res.append([val,nbr])
        
        res.sort(reverse=True)

        return [c[1] for c in res[:k]]
        