import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    static TreeNode build(Integer... vals) {
        if (vals.length == 0 || vals[0] == null) return null;
        TreeNode root = new TreeNode(vals[0]);
        Queue<TreeNode> q = new ArrayDeque<>();
        q.offer(root);
        int i = 1;
        while (i < vals.length) {
            TreeNode node = q.poll();
            if (vals[i] != null) {
                node.left = new TreeNode(vals[i]);
                q.offer(node.left);
            }
            i++;
            if (i < vals.length && vals[i] != null) {
                node.right = new TreeNode(vals[i]);
                q.offer(node.right);
            }
            i++;
        }
        return root;
    }

    static TreeNode randTree(Random rnd, int n) {
        if (n == 0) return null;
        int leftSize = rnd.nextInt(n);
        TreeNode root = new TreeNode(rnd.nextInt(201) - 100);
        root.left = randTree(rnd, leftSize);
        root.right = randTree(rnd, n - 1 - leftSize);
        return root;
    }

    static TreeNode chain(int n, boolean goLeft) {
        TreeNode root = null;
        for (int v = 0; v < n; v++) {
            TreeNode node = new TreeNode(v);
            if (goLeft) node.left = root;
            else node.right = root;
            root = node;
        }
        return root;
    }

    // 参考实现：DFS 时带上层号
    static void ref(TreeNode node, int depth, List<List<Integer>> res) {
        if (node == null) return;
        if (depth == res.size()) res.add(new ArrayList<>());
        res.get(depth).add(node.val);
        ref(node.left, depth + 1, res);
        ref(node.right, depth + 1, res);
    }

    static List<List<Integer>> ref(TreeNode root) {
        List<List<Integer>> res = new ArrayList<>();
        ref(root, 0, res);
        return res;
    }

    static void expect(Object want, Object got, String what) {
        if (!want.equals(got)) {
            throw new AssertionError("失败: " + what + " 期望 " + want + " 得到 " + got);
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        expect(List.of(List.of(3), List.of(9, 20), List.of(15, 7)),
                s.levelOrder(build(3, 9, 20, null, null, 15, 7)), "[3,9,20,null,null,15,7]");
        expect(List.of(List.of(1), List.of(2, 3), List.of(4, 5, 6)),
                s.levelOrder(build(1, 2, 3, 4, 5, null, 6)), "[1,2,3,4,5,null,6]");
        expect(List.of(List.of(1)), s.levelOrder(build(1)), "[1]");
        expect(List.of(), s.levelOrder(build()), "[]");
        expect(List.of(List.of(1), List.of(2)), s.levelOrder(build(1, 2)), "[1,2]");
        expect(List.of(List.of(1), List.of(2), List.of(3)),
                s.levelOrder(build(1, null, 2, null, 3)), "[1,null,2,null,3]");
        expect(List.of(List.of(1), List.of(2, 3), List.of(4, 5)),
                s.levelOrder(build(1, 2, 3, 4, null, null, 5)), "[1,2,3,4,null,null,5]");

        Random rnd = new Random(18);
        for (int round = 0; round < 500; round++) {
            TreeNode root = randTree(rnd, rnd.nextInt(81));
            expect(ref(root), s.levelOrder(root), "随机树");
        }
        for (boolean goLeft : new boolean[]{true, false}) {
            TreeNode root = chain(2000, goLeft);
            expect(ref(root), s.levelOrder(root), "链状树");
        }
        System.out.println("OK");
    }
}
