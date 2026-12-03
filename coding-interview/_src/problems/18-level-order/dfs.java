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
    public List<List<Integer>> levelOrder(TreeNode root) {
        List<List<Integer>> res = new ArrayList<>();
        dfs(root, 0, res);  // 根在第 0 层（对应 res.get(0)）
        return res;
    }

    // dfs：把 node 这棵树的每个节点，放进它所在层对应的列表里
    private void dfs(TreeNode node, int depth, List<List<Integer>> res) {
        if (node == null) {
            return;
        }
        // 第一次来到这一层：res 里还没有这层的列表，先开一个
        if (depth == res.size()) {
            res.add(new ArrayList<>());
        }
        res.get(depth).add(node.val);
        // 先左后右：同一层里左边的节点一定先被放进去，顺序就对了
        dfs(node.left, depth + 1, res);
        dfs(node.right, depth + 1, res);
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
        // 输出: [[3], [9, 20], [15, 7]]
        System.out.println(s.levelOrder(root1));
        TreeNode root2 = build(1, 2, 3, 4, 5, null, 6);
        // 输出: [[1], [2, 3], [4, 5, 6]]
        System.out.println(s.levelOrder(root2));
        TreeNode root3 = build(1);
        System.out.println(s.levelOrder(root3));  // 输出: [[1]]
        TreeNode root4 = build();  // 空树
        System.out.println(s.levelOrder(root4));  // 输出: []
    }
}
