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

        second = slow.next # this is saving the split
        slow.next = None # updating it to none
        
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
            first_next = first.next
            second_next = second.next

            first.next = second
            second.next = first_next

            first = first_next
            second = second_next