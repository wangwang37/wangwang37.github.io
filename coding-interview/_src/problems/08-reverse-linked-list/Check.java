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
                throw new AssertionError("结果链表比原链表长，可能出现了环");
            }
        }
        return out;
    }

    static void check(Solution s, List<Integer> values) {
        List<Integer> expect = new ArrayList<>(values);
        Collections.reverse(expect);
        List<Integer> got = toList(s.reverseList(build(values)), values.size());
        if (!got.equals(expect)) {
            throw new AssertionError("失败: " + values + " 得到 " + got);
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        int[][] fixed = {{}, {1}, {1, 2}, {2, 1}, {1, 2, 3}, {1, 2, 3, 4, 5},
                         {7, 7, 7}, {-5000, 0, 5000}, {0}};
        for (int[] arr : fixed) {
            List<Integer> values = new ArrayList<>();
            for (int v : arr) values.add(v);
            check(s, values);
        }
        Random rnd = new Random(206);
        for (int round = 0; round < 300; round++) {
            int n = rnd.nextInt(41);
            List<Integer> values = new ArrayList<>();
            for (int i = 0; i < n; i++) values.add(rnd.nextInt(10001) - 5000);
            check(s, values);
        }
        List<Integer> big = new ArrayList<>();
        for (int i = 0; i < 5000; i++) big.add(i);
        check(s, big);
        System.out.println("OK");
    }
}
