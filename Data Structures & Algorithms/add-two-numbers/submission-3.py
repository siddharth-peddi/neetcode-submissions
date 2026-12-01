# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0) # initializing a dummy node
        tail = dummy # both start at the same, tail moves
        carry = 0 

        while l1 or l2 or carry: # while we have any of them
            val1 = l1.val if l1 else 0 # if l1 exists or 0
            val2 = l2.val if l2 else 0 # same as above

            total = val1 + val2 + carry # calc. the total 

            digit = total % 10 # gives the last digit
            carry = total // 10 # gives the carry

            tail.next = ListNode(digit) # connect a new node to tail
            tail = tail.next # moving the tail

            if l1: # if l1 exists, move it
                l1 = l1.next
            if l2: # same as above
                l2 = l2.next
        
        return dummy.next # start with the head, skip dummy