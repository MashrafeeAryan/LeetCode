# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        """
        let's do one loop
        add all thea heads of linke list in the min heap
        if node.next:
            min_heap.append(node.next)
        node.next = second item we pop
        """

        min_heap = []
        i=0
        for head in lists:
            if head:
                heapq.heappush(min_heap, (head.val, i, head))
                i+=1
        
        head = ListNode()
        tail = head
        while min_heap:
            val,i, node = heapq.heappop(min_heap)
            tail.next = node
            tail = node
            if node.next:
                heapq.heappush(min_heap, (node.next.val, i, node.next))
                i+=1
        
        return head.next
