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
    public ListNode mergeTwoLists(ListNode list1, ListNode list2) {
        ListNode dummy = new ListNode(0);  // 哑节点：一个假的头，值随便
        ListNode tail = dummy;             // tail 永远指向新链表的最后一个节点
        // 两条都还有节点时，才需要比较谁小
        while (list1 != null && list2 != null) {
            if (list1.val <= list2.val) {
                tail.next = list1;   // 把 list1 的当前节点接到尾巴后面
                list1 = list1.next;  // list1 往后走一格
            } else {
                tail.next = list2;   // 把 list2 的当前节点接到尾巴后面
                list2 = list2.next;  // list2 往后走一格
            }
            tail = tail.next;  // 尾巴挪到刚接上的那个节点
        }
        // 至少有一条已经空了；另一条剩下的本来就有序，整段接上
        tail.next = (list1 != null) ? list1 : list2;
        return dummy.next;  // 哑节点后面的那个，才是真正的头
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
        ListNode head = s.mergeTwoLists(build(1, 2, 4), build(1, 3, 4));
        System.out.println(toList(head));  // 输出: [1, 1, 2, 3, 4, 4]
        head = s.mergeTwoLists(build(), build());
        System.out.println(toList(head));  // 输出: []
        head = s.mergeTwoLists(build(), build(0));
        System.out.println(toList(head));  // 输出: [0]
    }
}
