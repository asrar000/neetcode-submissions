# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        stack=[]
        stack.append(head)
        if(head is None or head.next is None):
            return head
      

        while(head.next is not None):
            head=head.next
            stack.append(head)
           
        temp=stack.pop()
        head=temp
        stack.append(head)
        # if(len(stack)<=1):
        #     if(len(stack)==1):
        #         head.next=None
        #     return head
        while(stack):
            # if(temp is None):
            #     stack.pop()
            #     continue 
            #     if(len(stack)>=1):
            #         head=stack.pop()
            #         stack.append(had)
            temp=stack.pop()
            if(len(stack)>=1):
                temp2=stack.pop()
                temp.next=temp2
                stack.append(temp2)
                # if(len(stack)!=1):
                #     stack.append(temp2)
            else:
                temp.next=None
            
        return head
            
        






        
        