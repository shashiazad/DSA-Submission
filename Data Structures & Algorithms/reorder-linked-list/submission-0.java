/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */

class Solution {
    public void reorderList(ListNode head) {
        if(head == null || head.next == null) return;
        ListNode temp = head;
        int count = 0;
        while(temp != null){
            count++;
            temp = temp.next;
        }
        int mid = (count - 1) / 2;
        System.out.print(count +", " + mid);
        ListNode firstHalf = head;
        for(int i = 0; i < mid; i++){
            firstHalf = firstHalf.next;
            
        }
        ListNode secondHalf = firstHalf.next;
        firstHalf.next = null;

        ListNode prev = null;
        ListNode curr = secondHalf;
        ListNode nxt = null;
        while(curr != null){
            nxt = curr.next;
            curr.next = prev;
            prev = curr;
            curr = nxt;
        }

        
        ListNode p1 = head;
        ListNode p2 = prev;
        while(p2 != null){
            ListNode nxt1 = p1.next;
            ListNode nxt2 = p2.next;
            p1.next = p2;
            p2.next = nxt1;
            p1 = nxt1;
            p2 = nxt2;
        }
    }
}
