class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        """
        U: we have car with max capacity of an input capacity at any given time
        -trips[i] = [numofpassengers, from, to]
        - our goal is it to see is it possible to pick and drop all te pasgenrs like trips mention withou exceding the capcity
        What is the starting  distance?
        assuming the starting istnace is trip[0][1]

        need 
        - variable to track current no of passengers
        dict with keys as location or kilometer and how many people to drop off theere
        Example 2
        number of passgers = 0
        {5: 2}
        {7: 3}
        - add number of passengers+number ofpassgers.
        - we check if < from is in trip_map:
        if any keys are there that less than = we remove all of their passengerars

        {1:2, {5}}
        """
        trips_dict = defaultdict(int)

        for people, start, end in trips:
            trips_dict[start] += people
            trips_dict[end] -= people
        
        people = 0
        for location in sorted(trips_dict):
            people+= trips_dict[location]
            if people > capacity:
                return False
        
        return True