import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    static void check(int[] nums) {
        int[] expect = nums.clone();
        Arrays.sort(expect);
        int[] got = new Solution().sortArray(nums.clone());
        if (!Arrays.equals(expect, got)) {
            String head = Arrays.toString(Arrays.copyOf(nums, Math.min(nums.length, 30)));
            throw new AssertionError("失败: " + head + " 长度=" + nums.length
                    + " 得到=" + Arrays.toString(got));
        }
    }

    static int[] same(int n, int v) {
        int[] a = new int[n];
        Arrays.fill(a, v);
        return a;
    }

    static int[] range(int from, int to, int step) {
        List<Integer> list = new ArrayList<>();
        for (int x = from; step > 0 ? x < to : x > to; x += step) list.add(x);
        int[] a = new int[list.size()];
        for (int k = 0; k < a.length; k++) a[k] = list.get(k);
        return a;
    }

    public static void main(String[] args) {
        int[][] fixed = {
            {}, {1}, {0}, {-7}, {2, 1}, {1, 2}, {3, 3}, {5, 2, 3, 1},
            {5, 1, 1, 2, 0, 0}, {6, 3, 8, 5, 2, 7, 4}, {-1, -5, 0, 5, 3},
            {50000, -50000, 0, 50000, -50000},
            same(300, 7), same(3000, -3), range(0, 300, 1), range(300, 0, -1),
            range(-2000, 2000, 1), range(2000, -2000, -1),
        };
        for (int[] nums : fixed) check(nums);

        Random rnd = new Random(14);
        int[] his = {0, 1, 3, 10, 100, 50000};
        for (int round = 0; round < 600; round++) {
            int n = rnd.nextInt(61);
            int hi = his[rnd.nextInt(his.length)];
            int[] nums = new int[n];
            for (int k = 0; k < n; k++) nums[k] = rnd.nextInt(2 * hi + 1) - hi;
            check(nums);
        }
        for (int round = 0; round < 20; round++) {
            int[] nums = new int[2000];
            for (int k = 0; k < nums.length; k++) nums[k] = rnd.nextInt(100001) - 50000;
            check(nums);
        }
        System.out.println("OK");
    }
}
