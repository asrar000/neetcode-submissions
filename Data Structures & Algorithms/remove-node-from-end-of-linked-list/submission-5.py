# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
      
        original_head=[]
        original_head.append(head)
        def reverse(head):
            if(head.next is None):
                original_head[0]=head
                return head
            reverse(head.next).next=head
            return head
        reverse(original_head[0]).next=None

        head=original_head[0]
        
        prev=head
        curr=head
        while(curr is not None):
            if(n<=1):
                if(prev!=curr):
                    prev.next=curr.next
                    curr.next=None
                else:
                    if(curr.next is not None):
                        original_head[0]=curr.next
                        curr.next=None
                    else:
                        return None
                break
            n-=1
            prev=curr
            curr=curr.next
        if(n==1):
            reverse(original_head[0]).next=None

            head=original_head[0]
            return head
        return None

