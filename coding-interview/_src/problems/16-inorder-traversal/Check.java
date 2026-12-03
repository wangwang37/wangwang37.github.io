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

    static List<Integer> ref(TreeNode node, List<Integer> out) {
        if (node == null) return out;
        ref(node.left, out);
        out.add(node.val);
        ref(node.right, out);
        return out;
    }

    static void expect(List<Integer> want, List<Integer> got, String what) {
        if (!want.equals(got)) {
            throw new AssertionError("失败: " + what + " 期望 " + want + " 得到 " + got);
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        expect(List.of(1, 3, 2), s.inorderTraversal(build(1, null, 2, 3)), "[1,null,2,3]");
        expect(List.of(), s.inorderTraversal(build()), "[]");
        expect(List.of(1), s.inorderTraversal(build(1)), "[1]");
        expect(List.of(4, 2, 5, 1, 3), s.inorderTraversal(build(1, 2, 3, 4, 5)), "[1,2,3,4,5]");
        expect(List.of(1, 2, 3, 4, 5, 6, 7),
                s.inorderTraversal(build(4, 2, 6, 1, 3, 5, 7)), "[4,2,6,1,3,5,7]");
        expect(List.of(2, 1), s.inorderTraversal(build(1, 2)), "[1,2]");
        expect(List.of(1, 2), s.inorderTraversal(build(1, null, 2)), "[1,null,2]");
        expect(List.of(1, 2, 3), s.inorderTraversal(build(3, 1, null, null, 2)), "[3,1,null,null,2]");

        Random rnd = new Random(16);
        for (int round = 0; round < 400; round++) {
            TreeNode root = randTree(rnd, rnd.nextInt(61));
            expect(ref(root, new ArrayList<>()), s.inorderTraversal(root), "随机树");
        }
        for (boolean goLeft : new boolean[]{true, false}) {
            TreeNode root = chain(2000, goLeft);
            expect(ref(root, new ArrayList<>()), s.inorderTraversal(root), "链状树");
        }
        System.out.println("OK");
    }
}
