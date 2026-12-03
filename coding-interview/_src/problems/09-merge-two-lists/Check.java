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

    static List<Integer> listOf(int... arr) {
        List<Integer> out = new ArrayList<>();
        for (int v : arr) out.add(v);
        return out;
    }

    static void check(Solution s, List<Integer> a, List<Integer> b) {
        List<Integer> expect = new ArrayList<>(a);
        expect.addAll(b);
        Collections.sort(expect);
        ListNode merged = s.mergeTwoLists(build(a), build(b));
        List<Integer> got = toList(merged, a.size() + b.size());
        if (!got.equals(expect)) {
            throw new AssertionError("失败: " + a + " + " + b + " 得到 " + got);
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        int[][][] fixed = {
            {{}, {}}, {{}, {0}}, {{0}, {}}, {{1, 2, 4}, {1, 3, 4}},
            {{1}, {2}}, {{2}, {1}}, {{5, 5}, {5, 5}}, {{1, 2, 3}, {4, 5, 6}},
            {{4, 5, 6}, {1, 2, 3}}, {{-100, 0, 100}, {-50, 50}}
        };
        for (int[][] c : fixed) {
            check(s, listOf(c[0]), listOf(c[1]));
        }
        Random rnd = new Random(21);
        for (int round = 0; round < 400; round++) {
            List<Integer> a = new ArrayList<>();
            List<Integer> b = new ArrayList<>();
            int n = rnd.nextInt(51), m = rnd.nextInt(51);
            for (int i = 0; i < n; i++) a.add(rnd.nextInt(201) - 100);
            for (int i = 0; i < m; i++) b.add(rnd.nextInt(201) - 100);
            Collections.sort(a);
            Collections.sort(b);
            check(s, a, b);
        }
        System.out.println("OK");
    }
}
