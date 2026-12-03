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
        // 第一步：两条链表各走一遍，把所有值倒进同一个 ArrayList
        List<Integer> values = new ArrayList<>();
        for (ListNode p = list1; p != null; p = p.next) {
            values.add(p.val);
        }
        for (ListNode p = list2; p != null; p = p.next) {
            values.add(p.val);
        }
        // 第二步：排序
        Collections.sort(values);
        // 第三步：按顺序新建节点，一个个接到新链表的尾巴上
        ListNode newHead = null;  // 新链表的头
        ListNode tail = null;     // 新链表的最后一个节点
        for (int v : values) {
            ListNode node = new ListNode(v);
            if (newHead == null) {  // 第一个节点要单独处理：它就是头
                newHead = node;
            } else {
                tail.next = node;   // 之后的节点：接到尾巴后面
            }
            tail = node;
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
        ListNode head = s.mergeTwoLists(build(1, 2, 4), build(1, 3, 4));
        System.out.println(toList(head));  // 输出: [1, 1, 2, 3, 4, 4]
        head = s.mergeTwoLists(build(), build(0));
        System.out.println(toList(head));  // 输出: [0]
    }
}
