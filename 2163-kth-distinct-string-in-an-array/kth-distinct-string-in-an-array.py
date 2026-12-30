from collections import Counter
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        """
        U:
        input: array of strings and k:int
        array:string
        k:int
        output is find kth distinct int
        edge case:
        if distint values < k
        return ""
        P:
        1.counter(arr) to get freq of strings
        2. loop through counter
        3. when we meet a freq of 1, disting +=1
        4. if distinct == k: return current key
        """
        arr_freq = Counter(arr)
        distinct = 0

        for string, freq in arr_freq.items():
            if freq == 1:
                distinct +=1
                if distinct == k:
                    return string
        return ""