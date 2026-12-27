class TimeMap:
    """
    key: (timestamp, value)

    """

    def __init__(self):
        self.map = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.map:
            return ""
        
        data = self.map[key]
        left = 0
        right = len(data)-1
        while left <= right:
            mid = (left+right)//2
            if data[mid][0] == timestamp:
                return data[mid][1]
            elif data[mid][0] > timestamp:
                right = mid -1
            elif data[mid][0] < timestamp:
                left = mid+1
        if right < 0 :
            return ""
        return data[right][1]


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)