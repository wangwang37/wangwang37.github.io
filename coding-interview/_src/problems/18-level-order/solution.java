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
        if (root == null) {  // 空树：直接返回；ArrayDeque 也不能放 null
            return res;
        }
        // 队列：先进先出；offer 放到队尾，poll 从队头取出
        Queue<TreeNode> queue = new ArrayDeque<>();
        queue.offer(root);  // 一开始只有根（第 1 层）
        while (!queue.isEmpty()) {
            // 关键：此刻队列里恰好是「一整层」的节点，先记下有几个
            int size = queue.size();
            List<Integer> level = new ArrayList<>();  // 装这一层的值
            // 只处理 size 个；循环中新加入的孩子属于下一层，这轮不碰
            for (int k = 0; k < size; k++) {
                TreeNode node = queue.poll();  // 从队头取出一个
                level.add(node.val);
                // 把非空的孩子排到队尾，下一轮再处理
                if (node.left != null) {
                    queue.offer(node.left);
                }
                if (node.right != null) {
                    queue.offer(node.right);
                }
            }
            res.add(level);  // 这一层处理完，整层放进答案
        }
        return res;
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
