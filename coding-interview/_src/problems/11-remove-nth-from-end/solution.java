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
    public ListNode removeNthFromEnd(ListNode head, int n) {
        // 哑节点接在 head 前面：就算要删的是头节点，它也有「前一个」
        ListNode dummy = new ListNode(0, head);
        ListNode slow = dummy;
        ListNode fast = dummy;
        // 第一步：fast 先走 n 步，和 slow 拉开 n 步的距离
        for (int i = 0; i < n; i++) {
            fast = fast.next;
        }
        // 第二步：两个一起走，直到 fast 停在最后一个节点上
        while (fast.next != null) {
            slow = slow.next;
            fast = fast.next;
        }
        // 这时 slow 正好在要删节点的前一个：让它直接跳过要删的节点
        slow.next = slow.next.next;
        // 头节点可能已经被删了，所以返回 dummy.next，而不是 head
        return dummy.next;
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
        ListNode head = s.removeNthFromEnd(build(1, 2, 3, 4, 5), 2);
        System.out.println(toList(head));  // 输出: [1, 2, 3, 5]
        head = s.removeNthFromEnd(build(1), 1);
        System.out.println(toList(head));  // 输出: []
        head = s.removeNthFromEnd(build(1, 2), 1);
        System.out.println(toList(head));  // 输出: [1]
        head = s.removeNthFromEnd(build(1, 2), 2);  // 删的是头节点
        System.out.println(toList(head));  // 输出: [2]
    }
}
