import heapq

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        min_heap = []

        for i, head in enumerate(lists):
            if head is not None:
                heapq.heappush(min_heap, (head.val, i, head))

        dummy = ListNode()
        tail = dummy

        while min_heap:
            val, i, curr_node = heapq.heappop(min_heap)

            if curr_node.next is not None:
                heapq.heappush(min_heap, (curr_node.next.val, i, curr_node.next))

            tail.next = curr_node
            tail = curr_node

        return dummy.next