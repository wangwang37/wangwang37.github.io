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
    public ListNode mergeTwoLists(ListNode list1, ListNode list2) {
        // 递归出口：有一条是空的，合并结果就是另一条
        if (list1 == null) {
            return list2;
        }
        if (list2 == null) {
            return list1;
        }
        // 两个头里小的那个，就是合并后的头；
        // 它后面接上「剩下的部分合并后的结果」（交给递归去做）
        if (list1.val <= list2.val) {
            list1.next = mergeTwoLists(list1.next, list2);
            return list1;
        } else {
            list2.next = mergeTwoLists(list1, list2.next);
            return list2;
        }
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
        ListNode head = s.mergeTwoLists(build(1, 2, 4), build(1, 3, 4));
        System.out.println(toList(head));  // 输出: [1, 1, 2, 3, 4, 4]
        head = s.mergeTwoLists(build(), build());
        System.out.println(toList(head));  // 输出: []
        head = s.mergeTwoLists(build(), build(0));
        System.out.println(toList(head));  // 输出: [0]
    }
}
