import java.util.*;

// 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode {
    int val;        // 这个节点存的值
    ListNode next;  // 指向下一个节点；最后一个节点的 next 是 null

    ListNode() {}
    ListNode(int val) { this.val = val; }
    ListNode(int val, ListNode next) { this.val = val; this.next = next; }
}

class Solution {
    public ListNode reverseList(ListNode head) {
        ListNode prev = null;  // 已经反转好的那一段的头，一开始是 null
        ListNode cur = head;   // 当前要「掉头」的节点
        while (cur != null) {
            ListNode nxt = cur.next;  // ① 先记住后面的路
            cur.next = prev;          // ② 掉头：指向前一个节点
            prev = cur;               // ③ prev 往前挪一格
            cur = nxt;                // ④ cur 往前挪一格
        }
        return prev;  // cur 变成 null 时，prev 就是新的头
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    // build 和 toList 只是为了测试（数组 <-> 链表互相转换），面试不用写
    // int... values 表示可以传任意多个 int，在方法里当数组用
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
        head = s.reverseList(build());  // 空链表
        System.out.println(toList(head));  // 输出: []
    }
}
