class Solution:
    def findWinners(self, matches: list[list[int]]) -> list[list[int]]:
        """
        Goal: we need to raturn of asnwer where of index 0 gives list of players that never and answer of index ives a lsit plaers that lost exactly one match
        THe input is matches where[winner, loser]

        Can a a pleyer lose more than one match?
        -a dict with winning players as keys and the values would the players who lose to them appended in a list
        so {
        5: [6,7]
        }
        to find the players that ahve never lost a match
        - we can look at the values
        - but for that we need loop through O(n)
        - all the keys are the players that have won. 
        - if there are not in values, they never lost
        answer[1]
        - we loop through the values add it to seen and if it is already that from not seen
        a dict players as key: how many times they lost values
        """

        #If we create frequcny map uusing plpayers to to their loss count

        loss_count = defaultdict(int)

        for winner, loser in matches:
            if loss_count[winner] == 0:
                loss_count[winner] = 0
            loss_count[loser]+=1
        
        answer = [[], []]

        for player, loss in loss_count.items():
            if loss == 1:
                answer[1].append(player)
            elif loss == 0:
                answer[0].append(player)
        answer[0].sort()
        answer[1].sort()
        return answer
