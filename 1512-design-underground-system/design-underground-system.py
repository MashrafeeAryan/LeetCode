class UndergroundSystem:

    """
    data strcutre:
    check in
    checkout
    id: time
    stationa name
    what if we have a dict
    of (start, end) : it stores the sum of the time o passengers/passengers
    check in: id: (time, station)
    checkoutL id: (time, station)
    (checkIn station, endstation): (totalTime, people)
    """
    def __init__(self):
        self.check_in = defaultdict(tuple)
        self.check_out = defaultdict(tuple)
        self.avg_time = defaultdict(tuple)

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.check_in[id] = (t, stationName)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        self.check_out[id] = (t, stationName)
        startTime, startStation = self.check_in[id]
        totalTime = t - startTime
        if self.avg_time[(startStation, stationName)]:
            station_time, people = self.avg_time[(startStation, stationName)]
            self.avg_time[(startStation, stationName)] = ((station_time+totalTime), (people+1))
        else:
            self.avg_time[(startStation, stationName)] = (totalTime, 1)
    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total_time, people = self.avg_time[(startStation, endStation)]
        return total_time/people


# Your UndergroundSystem object will be instantiated and called as such:
# obj = UndergroundSystem()
# obj.checkIn(id,stationName,t)
# obj.checkOut(id,stationName,t)
# param_3 = obj.getAverageTime(startStation,endStation)