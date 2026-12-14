# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        temp=head
        c=0
        while temp:
            c+=1
            temp=temp.next
        if c==1 and n==1:
            return
        if n==c:
            head=head.next
        temp=head    
        fast=head
        slow=head
        for _ in range(c-n):
            fast=fast.next
        for _ in range(c-n-1):
            slow=slow.next
        slow.next=fast.next
        temp=head    
        return head
