// 链表节点：一个值 + 一个指向下一个节点的「箭头」
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
    ListNode(int val, ListNode next) { this.val = val; this.next = next; }
}

// 二叉树节点：一个值 + 左孩子 + 右孩子
class TreeNode {
    int val;
    TreeNode left, right;
    TreeNode(int val) { this.val = val; }
    TreeNode(int val, TreeNode left, TreeNode right) {
        this.val = val;
        this.left = left;
        this.right = right;
    }
}

public class Main {
    public static void main(String[] args) {
        // 手动搭一个链表 1 -> 2 -> 3
        ListNode head = new ListNode(1, new ListNode(2, new ListNode(3)));
        ListNode cur = head;
        while (cur != null) {
            System.out.print(cur.val + " ");
            cur = cur.next;  // 顺着箭头走到下一个节点
        }
        System.out.println();  // 输出: 1 2 3

        // 手动搭一棵树：根是 1，左孩子 2，右孩子 3
        TreeNode root = new TreeNode(1, new TreeNode(2), new TreeNode(3));
        System.out.println(root.left.val + " " + root.right.val);
        // 输出: 2 3
        System.out.println(root.left.left == null);  // 输出: true
    }
}
