class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        """
        U:
        P:
        the dict will contain the position we start at
        and add two passengers
        and -= atpositon 5
        {
        1: 2
        6: -2
        3: 3
        8:-3
        }
        2.lop min(kyes), max(keys)
        """

        diff_dict = defaultdict(int)

        for people, start, end in trips:
            diff_dict[start]+=people
            diff_dict[end]-=people
        
        curr_capacity = 0
        min_p = min(diff_dict.keys())
        max_p = max(diff_dict.keys())
        for position in range(min_p, max_p):
            curr_capacity+=diff_dict[position]
            if curr_capacity > capacity:
                return False
        return True