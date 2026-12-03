import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    static ListNode build(int[] values, int pos) {
        if (values.length == 0) return null;
        ListNode[] nodes = new ListNode[values.length];
        for (int i = 0; i < values.length; i++) nodes[i] = new ListNode(values[i]);
        for (int i = 0; i + 1 < values.length; i++) nodes[i].next = nodes[i + 1];
        if (pos >= 0) nodes[values.length - 1].next = nodes[pos];
        return nodes[0];
    }

    static void check(Solution s, int[] values, int pos) {
        boolean expect = pos >= 0 && values.length > 0;
        boolean got = s.hasCycle(build(values, pos));
        if (got != expect) {
            throw new AssertionError("失败: " + Arrays.toString(values) + " pos=" + pos + " 得到 " + got);
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        int[][] arrs = {{}, {1}, {1}, {1, 2}, {1, 2}, {1, 2}, {3, 2, 0, -4}, {1, 2, 3, 4},
                        {1, 2, 3}, {7, 7, 7, 7}, {1, 2, 1}, {5, 5}};
        int[] poses = {-1, -1, 0, -1, 0, 1, 1, -1, -1, -1, -1, -1};
        for (int k = 0; k < arrs.length; k++) {
            check(s, arrs[k], poses[k]);
        }
        Random rnd = new Random(141);
        for (int round = 0; round < 400; round++) {
            int n = rnd.nextInt(61);
            int[] values = new int[n];
            for (int i = 0; i < n; i++) values[i] = rnd.nextInt(7) - 3;  // 故意让值大量重复
            int pos = n == 0 ? -1 : rnd.nextInt(n + 1) - 1;
            if (rnd.nextDouble() < 0.3) pos = -1;
            check(s, values, pos);
        }
        int n = 10000;
        int[] big = new int[n];
        for (int i = 0; i < n; i++) big[i] = i;
        for (int pos : new int[]{-1, 0, n - 1, n / 2}) {
            check(s, big, pos);
        }
        System.out.println("OK");
    }
}
