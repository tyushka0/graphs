from heapq import heappush, heappop


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists):
        heap = []
        for i, node in enumerate(lists):
            if node:
                # Индекс списка разрешает равенство значений в куче.
                heappush(heap, (node.val, i, node))
        dummy = ListNode()
        tail = dummy
        while heap:
            value, i, node = heappop(heap)
            tail.next = node
            tail = node
            if node.next:
                heappush(heap, (node.next.val, i, node.next))
        return dummy.next


if __name__ == "__main__":
    lists = []
    for row in [[1, 4, 5], [1, 3, 4], [2, 6]]:
        head = None
        for x in reversed(row):
            head = ListNode(x, head)
        lists.append(head)
    node = Solution().mergeKLists(lists)
    answer = []
    while node:
        answer.append(node.val)
        node = node.next
    print(answer)
