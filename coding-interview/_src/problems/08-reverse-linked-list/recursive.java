import java.util.*;

// 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode {
    int val;
    ListNode next;

    ListNode() {}
    ListNode(int val) { this.val = val; }
    ListNode(int val, ListNode next) { this.val = val; this.next = next; }
}

class Solution {
    public ListNode reverseList(ListNode head) {
        // 递归出口：空链表或只剩一个节点，反转后还是它自己
        if (head == null || head.next == null) {
            return head;
        }
        // 相信递归：把 head 后面的那一段整个反转，拿到那一段的新头
        ListNode newHead = reverseList(head.next);
        // head.next 还指着原来的第二个节点，它现在是反转后那一段的尾巴
        head.next.next = head;  // 让那个尾巴掉头指回 head
        head.next = null;       // head 成为新的尾巴；不断开会和下一个互相指
        return newHead;         // 新头一路原样往上返回
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    // build 和 toList 只是为了测试（数组 <-> 链表互相转换），面试不用写
    static ListNode build(int... values) {
        ListNode head = null;
        for (int i = values.length - 1; i >= 0; i--) {
            head = new ListNode(values[i], head);  // 插到最前面
        }
        return head;
    }

    static List<Integer> toList(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode p = head; p != null; p = p.next) {
            values.add(p.val);
        }
        return values;
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        ListNode head = s.reverseList(build(1, 2, 3, 4, 5));
        System.out.println(toList(head));  // 输出: [5, 4, 3, 2, 1]
        head = s.reverseList(build(1, 2));
        System.out.println(toList(head));  // 输出: [2, 1]
        head = s.reverseList(build());
        System.out.println(toList(head));  // 输出: []
    }
}
