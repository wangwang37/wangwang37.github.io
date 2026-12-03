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
    public boolean hasCycle(ListNode head) {
        ListNode slow = head;  // 乌龟：每次走一步
        ListNode fast = head;  // 兔子：每次走两步
        // fast 要走两步，所以 fast 和 fast.next 都不能是 null
        while (fast != null && fast.next != null) {
            slow = slow.next;       // 慢指针走一步
            fast = fast.next.next;  // 快指针走两步
            // 对象用 == 比较的是「是不是同一个对象」，正是我们要的
            if (slow == fast) {
                return true;  // 追上了，有环
            }
        }
        return false;  // fast 走到了尽头；有尽头就没有环
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    // build 只是为了测试，面试不用写：按 values 建链表，
    // pos >= 0 时把尾节点的 next 连回第 pos 个节点（从 0 数），形成环
    static ListNode build(int[] values, int pos) {
        if (values.length == 0) {
            return null;
        }
        ListNode[] nodes = new ListNode[values.length];
        for (int i = 0; i < values.length; i++) {
            nodes[i] = new ListNode(values[i]);  // 先把节点都建出来
        }
        for (int i = 0; i + 1 < values.length; i++) {
            nodes[i].next = nodes[i + 1];        // 依次连起来
        }
        if (pos >= 0) {
            nodes[values.length - 1].next = nodes[pos];  // 尾巴连回去
        }
        return nodes[0];
    }

    // 注意：带环的链表不能转成 List 打印，会永远走不完，所以只打印结果
    public static void main(String[] args) {
        Solution s = new Solution();
        ListNode a = build(new int[]{3, 2, 0, -4}, 1);
        System.out.println(s.hasCycle(a));  // 输出: true
        ListNode b = build(new int[]{1, 2}, 0);
        System.out.println(s.hasCycle(b));  // 输出: true
        ListNode c = build(new int[]{1, 2, 3, 4}, -1);
        System.out.println(s.hasCycle(c));  // 输出: false
        ListNode d = build(new int[]{1}, -1);
        System.out.println(s.hasCycle(d));  // 输出: false
        ListNode e = build(new int[]{}, -1);
        System.out.println(s.hasCycle(e));  // 输出: false
    }
}
