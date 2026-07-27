# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummynode=ListNode()
        head=dummynode
        i=list1
        j=list2
        while(i is not None and j is not None):
            if(j.val>= i.val):
                dummynode.next=i
                dummynode=i
                i=i.next
            else:
                dummynode.next=j
                dummynode=j
                j=j.next
        while i:
            dummynode.next=i
            dummynode=i
            i=i.next
        while j:
            dummynode.next=j
            dummynode=j
            j=j.next
        return head.next
