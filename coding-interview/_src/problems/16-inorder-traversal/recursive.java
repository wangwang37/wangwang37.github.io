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
    public List<Integer> inorderTraversal(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        dfs(root, res);
        return res;
    }

    // dfs(node, res)：把「以 node 为根的这棵树」按中序追加到 res 里
    private void dfs(TreeNode node, List<Integer> res) {
        // 结束条件：空树，什么都不用做
        if (node == null) {
            return;
        }
        dfs(node.left, res);   // 1) 先把左子树整个遍历完
        res.add(node.val);     // 2) 再访问根（中序：根在中间）
        dfs(node.right, res);  // 3) 最后遍历右子树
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
        TreeNode root1 = build(1, null, 2, 3);
        System.out.println(s.inorderTraversal(root1));  // 输出: [1, 3, 2]
        TreeNode root2 = build(1, 2, 3, 4, 5);
        System.out.println(s.inorderTraversal(root2));  // 输出: [4, 2, 5, 1, 3]
        TreeNode root3 = build();  // 空树
        System.out.println(s.inorderTraversal(root3));  // 输出: []
        TreeNode root4 = build(1);
        System.out.println(s.inorderTraversal(root4));  // 输出: [1]
    }
}
