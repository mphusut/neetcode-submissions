class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        topValues = []
        frequency ={}

        for i in range(len(nums)):
            frequency[nums[i]] = frequency.get(nums[i],0) + 1
        for j in range(k):
            max_key = max(frequency, key=frequency.get)
            topValues.append(max_key)
            frequency.pop(max_key)
        return topValues
        

        