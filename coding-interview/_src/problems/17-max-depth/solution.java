import java.util.*;

// 二叉树节点：LeetCode 已经帮你定义好，面试时可能要自己写
class TreeNode {
    int val;         // 节点里存的数
    TreeNode left;   // 左孩子（没有就是 null）
    TreeNode right;  // 右孩子（没有就是 null）

    TreeNode() {}
    TreeNode(int val) { this.val = val; }
    TreeNode(int val, TreeNode left, TreeNode right) {
        this.val = val;
        this.left = left;
        this.right = right;
    }
}

class Solution {
    // 函数的含义：返回「以 root 为根的这棵树」的最大深度
    public int maxDepth(TreeNode root) {
        // 最小的情况：空树一个节点都没有，深度是 0
        if (root == null) {
            return 0;
        }
        // 相信递归：直接拿到左、右子树各自的最大深度
        int leftDepth = maxDepth(root.left);
        int rightDepth = maxDepth(root.right);
        // 拼出答案：取更深的那一边，再加上根节点自己这 1 层
        return Math.max(leftDepth, rightDepth) + 1;
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    // 只是为了测试，面试不用写：按 LeetCode 的层序数组规则建树，null 表示空
    static TreeNode build(Integer... vals) {
        if (vals.length == 0 || vals[0] == null) {
            return null;
        }
        TreeNode root = new TreeNode(vals[0]);
        Queue<TreeNode> queue = new ArrayDeque<>();  // 排队等着「领孩子」的节点
        queue.offer(root);
        int i = 1;  // vals 里下一个要用的位置
        while (i < vals.length) {
            TreeNode node = queue.poll();
            if (vals[i] != null) {
                node.left = new TreeNode(vals[i]);
                queue.offer(node.left);
            }
            i++;
            if (i < vals.length && vals[i] != null) {
                node.right = new TreeNode(vals[i]);
                queue.offer(node.right);
            }
            i++;
        }
        return root;
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        TreeNode root1 = build(3, 9, 20, null, null, 15, 7);
        System.out.println(s.maxDepth(root1));  // 输出: 3
        TreeNode root2 = build(1, null, 2);
        System.out.println(s.maxDepth(root2));  // 输出: 2
        TreeNode root3 = build();  // 空树
        System.out.println(s.maxDepth(root3));  // 输出: 0
        TreeNode root4 = build(1);
        System.out.println(s.maxDepth(root4));  // 输出: 1
    }
}
