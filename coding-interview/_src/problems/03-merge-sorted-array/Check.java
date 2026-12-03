import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    static void check(Solution s, int[] a, int[] b) {
        a = a.clone();
        b = b.clone();
        Arrays.sort(a);
        Arrays.sort(b);
        int m = a.length, n = b.length;
        int[] nums1 = Arrays.copyOf(a, m + n);  // 后面 n 个位置补 0
        int[] want = Arrays.copyOf(a, m + n);
        System.arraycopy(b, 0, want, m, n);
        Arrays.sort(want);
        s.merge(nums1, m, b.clone(), n);  // 必须原地修改 nums1
        if (!Arrays.equals(nums1, want)) {
            throw new AssertionError("失败: " + Arrays.toString(a) + " + " + Arrays.toString(b)
                    + " 得到 " + Arrays.toString(nums1));
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        int[][][] cases = {
            {{1, 2, 3}, {2, 5, 6}}, {{1}, {}}, {{}, {1}}, {{4, 5, 6}, {1, 2, 3}},
            {{1, 2, 3}, {4, 5, 6}}, {{2, 2}, {2, 2}}, {{0}, {0}}, {{-1, 0}, {-3}},
            {{1, 5, 9}, {2}}, {{7}, {1, 2, 3, 8}}, {{-1000000000}, {1000000000}}, {{}, {}},
        };
        for (int[][] c : cases) check(s, c[0], c[1]);
        Random rnd = new Random(3);
        for (int round = 0; round < 500; round++) {
            int[] a = new int[rnd.nextInt(16)];
            int[] b = new int[rnd.nextInt(16)];
            for (int i = 0; i < a.length; i++) a[i] = rnd.nextInt(41) - 20;
            for (int i = 0; i < b.length; i++) b[i] = rnd.nextInt(41) - 20;
            check(s, a, b);
        }
        System.out.println("OK");
    }
}
