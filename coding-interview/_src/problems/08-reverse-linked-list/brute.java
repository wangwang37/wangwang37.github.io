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
        // 第一步：从头走到尾，把每个节点的值按顺序存进 ArrayList
        List<Integer> values = new ArrayList<>();
        for (ListNode cur = head; cur != null; cur = cur.next) {
            values.add(cur.val);
        }
        // 第二步：倒着读，新建节点，一个一个接到新链表的尾巴上
        ListNode newHead = null;  // 新链表的头
        ListNode tail = null;     // 新链表的最后一个节点
        for (int i = values.size() - 1; i >= 0; i--) {
            ListNode node = new ListNode(values.get(i));
            if (newHead == null) {  // 第一个节点没有前一个可接，它就是头
                newHead = node;
            } else {
                tail.next = node;   // 接到尾巴后面
            }
            tail = node;            // 新节点成为新的尾巴
        }
        return newHead;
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
        head = s.reverseList(build());
        System.out.println(toList(head));  // 输出: []
    }
}
