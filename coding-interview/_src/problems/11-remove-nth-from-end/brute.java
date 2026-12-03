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
    public ListNode removeNthFromEnd(ListNode head, int n) {
        // 第一遍：数一数一共有多少个节点
        int length = 0;
        for (ListNode cur = head; cur != null; cur = cur.next) {
            length++;
        }
        // 倒数第 n 个 = 正数第 length - n + 1 个（从 1 开始数）
        // 它的前一个是正数第 length - n 个：从 dummy 出发走 length - n 步
        ListNode dummy = new ListNode(0, head);  // 删头节点时它就是「前一个」
        ListNode prev = dummy;
        // 第二遍：走到要删节点的前一个
        for (int i = 0; i < length - n; i++) {
            prev = prev.next;
        }
        prev.next = prev.next.next;  // 跳过要删的节点
        return dummy.next;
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
        ListNode head = s.removeNthFromEnd(build(1, 2, 3, 4, 5), 2);
        System.out.println(toList(head));  // 输出: [1, 2, 3, 5]
        head = s.removeNthFromEnd(build(1, 2), 2);  // 删的是头节点
        System.out.println(toList(head));  // 输出: [2]
    }
}
