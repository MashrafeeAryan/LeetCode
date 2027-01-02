class Solution:
    def countMentions(self, numberOfUsers: int, events: List[List[str]]) -> List[int]:
        """
        mentions[i] i is the index and id numer and we have torutn how many meniosn rhey have
        id numebrs 0 to numbers of users -1 
        the ids are seperates by space
        event, timestamp, id
        if its message
        they are onlien but there ight instances where somoen goes offlien
        """
        events.sort(key=lambda x: (int(x[1]), x[0] != "OFFLINE"))
        result = [0] * numberOfUsers
        all_mentions = 0
        offline = defaultdict(int)
        for event, timestamp, ids in events:
            if event == "MESSAGE":
                if ids == "HERE":
                    for user, time in offline.items():
                        if time > int(timestamp):
                            result[user]-=1
                    all_mentions+=1
                elif ids == "ALL":
                    all_mentions+=1
                else:
                    array = ids.split()
                    for num in array:
                        result[int(num[2:])]+=1
            else:
                offline[int(ids)] = int(timestamp)+60
        for idx, nums in enumerate(result):
            result[idx]+=all_mentions
        
        return result