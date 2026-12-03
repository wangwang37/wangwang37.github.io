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
    public int maxDepth(TreeNode root) {
        if (root == null) {
            return 0;
        }
        // 队列：先进先出；offer 放到队尾，poll 从队头取出
        Queue<TreeNode> queue = new ArrayDeque<>();
        queue.offer(root);  // 一开始只有根（第 1 层）
        int depth = 0;
        while (!queue.isEmpty()) {
            // 进入循环时，队列里恰好是「一整层」的节点
            depth++;                  // 每处理完一层，层数 +1
            int size = queue.size();  // 这一层有几个节点，先记下来
            for (int k = 0; k < size; k++) {
                TreeNode node = queue.poll();  // 从队头取出一个
                // 把它的孩子排到队尾（ArrayDeque 不能放 null，先判断）
                if (node.left != null) {
                    queue.offer(node.left);
                }
                if (node.right != null) {
                    queue.offer(node.right);
                }
            }
        }
        return depth;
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
