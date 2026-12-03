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

    static int ref(TreeNode node) {
        if (node == null) return 0;
        return Math.max(ref(node.left), ref(node.right)) + 1;
    }

    static void expect(int want, int got, String what) {
        if (want != got) {
            throw new AssertionError("失败: " + what + " 期望 " + want + " 得到 " + got);
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        expect(3, s.maxDepth(build(3, 9, 20, null, null, 15, 7)), "[3,9,20,null,null,15,7]");
        expect(2, s.maxDepth(build(1, null, 2)), "[1,null,2]");
        expect(0, s.maxDepth(build()), "[]");
        expect(1, s.maxDepth(build(1)), "[1]");
        expect(3, s.maxDepth(build(1, 2, 3, 4, 5)), "[1,2,3,4,5]");
        expect(2, s.maxDepth(build(1, 2)), "[1,2]");
        expect(4, s.maxDepth(build(1, null, 2, null, 3, null, 4)), "[1,null,2,null,3,null,4]");
        expect(4, s.maxDepth(build(0, 0, 0, 0, null, null, 0, null, 0)), "[0,0,0,0,null,null,0,null,0]");

        Random rnd = new Random(17);
        for (int round = 0; round < 500; round++) {
            TreeNode root = randTree(rnd, rnd.nextInt(81));
            expect(ref(root), s.maxDepth(root), "随机树");
        }
        for (boolean goLeft : new boolean[]{true, false}) {
            expect(2000, s.maxDepth(chain(2000, goLeft)), "链状树");
        }
        System.out.println("OK");
    }
}
