class Solution:
    def fullBloomFlowers(self, flowers: list[list[int]], people: list[int]) -> list[int]:
        # so in theory we want people[i] and see if it falls inside the intervals of flowers
        # if they do we icnrease count by 1
        # we have to check every intervals for every person
        # O(n^2)
        # urte force now optimized
        #What are we repeating?
        # checkign the interval for every person. 
        # the inde o fht eflwoer deont amketter htat much
        # if we order all flowers intervals by start time we can see if the person comes before that start time if we put them in dict whihc will be O(1) lookup we will just put them in dit ones. the dit will hav start time and orespdning index. we oly use the index after the person comes or if person comes at we go index of flowers that have start time after two

        bloom_dict = defaultdict(int)
        for start, end in flowers:
            bloom_dict[start] +=1
            bloom_dict[end+1]-=1
        
        times = sorted(bloom_dict.keys())

        prefix_sum = defaultdict(int)
        curr_sum = 0
        for time in times:
            curr_sum += bloom_dict[time]
            prefix_sum[time]= curr_sum
        answer = [0]*len(people)
        for idx, target in enumerate(people):
            if target in prefix_sum:
                answer[idx] = prefix_sum[target]
                continue
            left, right = 0, len(times)
            while left < right:
                # we are trying to find the geatest pssible number closest to target
                # it shoudlt matcch targe
                mid = (left+right)//2 
            
                if target > times[mid]:
                    left = mid + 1
                elif target < times[mid]:
                    right = mid
            answer[idx] = prefix_sum[times[right-1]]
        return answer