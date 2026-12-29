# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count=0
        curr=head
        while curr:
            count+=1
            curr=curr.next
        need=count-n
        dummy=ListNode()
        dummy.next=head
        head=dummy

        for i in range(need):
            head=head.next
        head.next=head.next.next
        return dummy.next

        




        