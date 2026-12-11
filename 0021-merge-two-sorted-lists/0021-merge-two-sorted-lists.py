# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        temp1=list1
        temp2=list2
        new = ListNode()
        temp = new
        while temp1 and temp2:
            if temp1.val<temp2.val:
                temp.next = ListNode(temp1.val)
                temp1=temp1.next
            else:
                temp.next = ListNode(temp2.val)
                temp2=temp2.next
            temp = temp.next

        if temp1:
            temp.next = temp1
        else:
            temp.next = temp2
        return new.next


