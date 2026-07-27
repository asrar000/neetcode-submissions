# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if(head is None or head.next is None):
            return head
        prev_head=[]
        prev_head.append(head)
        def reverse(i):
            if(i.next is None):
                prev_head[0]=i
                return i
            reverse(i.next).next=i
            return i 
        reverse(prev_head[0]).next=None
        head=prev_head[0]
        return head

            
        






        
        