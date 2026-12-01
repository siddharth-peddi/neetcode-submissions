# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
    # head = 1 - 2 - 3 - 4 - 5 to 1 - 5 - 2 - 4 - 3        
        slow = head
        fast = head

        while fast.next and fast.next.next: # while they still exist
            slow = slow.next # moving it one step
            fast = fast.next.next # moving it two to find the mid

        second = slow.next # remembering the head of the second half
        slow.next = None # disconecting
        
        # this is reversing the second half
        prev = None
        curr = second

        # reversing the second half of the linked list classic
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        # merging
        first = head
        second = prev

        while second:
            # saving the next node
            first_next = first.next
            second_next = second.next
            
            # connecting the pointer
            first.next = second
            second.next = first_next

            # moving
            first = first_next
            second = second_next