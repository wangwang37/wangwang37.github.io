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
    public boolean hasCycle(ListNode head) {
        // 记录走过的「节点」——存的是节点对象本身，不是节点的值
        Set<ListNode> seen = new HashSet<>();
        ListNode cur = head;
        while (cur != null) {
            if (seen.contains(cur)) {  // 这个节点以前来过：有环
                return true;
            }
            seen.add(cur);             // 第一次来，记下来
            cur = cur.next;
        }
        return false;  // 走到了 null，链表有尽头，没有环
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

    public static void main(String[] args) {
        Solution s = new Solution();
        ListNode a = build(new int[]{3, 2, 0, -4}, 1);
        System.out.println(s.hasCycle(a));  // 输出: true
        // 值有重复但没有环：存节点不会误判，存值就会误判
        ListNode b = build(new int[]{1, 2, 1}, -1);
        System.out.println(s.hasCycle(b));  // 输出: false
    }
}
