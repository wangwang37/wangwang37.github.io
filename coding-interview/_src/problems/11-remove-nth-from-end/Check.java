import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    static ListNode build(List<Integer> values) {
        ListNode head = null;
        for (int i = values.size() - 1; i >= 0; i--) {
            head = new ListNode(values.get(i), head);
        }
        return head;
    }

    // 节点数超过 limit 说明结果里出现了环或多余节点
    static List<Integer> toList(ListNode head, int limit) {
        List<Integer> out = new ArrayList<>();
        for (ListNode p = head; p != null; p = p.next) {
            out.add(p.val);
            if (out.size() > limit) {
                throw new AssertionError("结果链表太长，可能出现了环");
            }
        }
        return out;
    }

    static void check(Solution s, List<Integer> values, int n) {
        List<Integer> expect = new ArrayList<>(values);
        expect.remove(values.size() - n);  // 按下标删除：倒数第 n 个
        List<Integer> got = toList(s.removeNthFromEnd(build(values), n), values.size());
        if (!got.equals(expect)) {
            throw new AssertionError("失败: " + values + " n=" + n + " 得到 " + got);
        }
    }

    static List<Integer> listOf(int... arr) {
        List<Integer> out = new ArrayList<>();
        for (int v : arr) out.add(v);
        return out;
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        int[][] arrs = {{1, 2, 3, 4, 5}, {1}, {1, 2}, {1, 2}, {1, 2, 3}, {1, 2, 3}, {5, 5, 5}, {0, 0}};
        int[] ns = {2, 1, 1, 2, 3, 1, 2, 2};
        for (int k = 0; k < arrs.length; k++) {
            check(s, listOf(arrs[k]), ns[k]);
        }
        Random rnd = new Random(19);
        for (int round = 0; round < 400; round++) {
            int size = 1 + rnd.nextInt(30);
            List<Integer> values = new ArrayList<>();
            for (int i = 0; i < size; i++) values.add(rnd.nextInt(101));
            check(s, values, 1 + rnd.nextInt(size));
        }
        List<Integer> values = new ArrayList<>();
        for (int i = 0; i < 30; i++) values.add(i);
        for (int n = 1; n <= 30; n++) {
            check(s, values, n);
        }
        System.out.println("OK");
    }
}
