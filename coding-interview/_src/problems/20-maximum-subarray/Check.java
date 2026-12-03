import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    static int reference(int[] nums) {
        int best = Integer.MIN_VALUE;
        for (int i = 0; i < nums.length; i++) {
            for (int j = i; j < nums.length; j++) {
                int sum = 0;
                for (int k = i; k <= j; k++) sum += nums[k];
                best = Math.max(best, sum);
            }
        }
        return best;
    }

    static void check(Solution s, int[] nums) {
        int got = s.maxSubArray(nums.clone());
        int want = reference(nums);
        if (got != want) {
            throw new AssertionError("失败: " + Arrays.toString(nums) + " 期望 " + want + " 得到 " + got);
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        int[][] cases = {
            {-2, 1, -3, 4, -1, 2, 1, -5, 4}, {1}, {5, 4, -1, 7, 8}, {-3, -1, -2},
            {-1}, {0}, {-2, -1}, {1, -2}, {2, -1, 2}, {-1, 0, -2}, {3, -10, 3},
            {-10000, -10000}, {10000, 10000, 10000, 10000, 10000}, {1, 2, -100, 3, 4}, {-5, 0, -5},
        };
        for (int[] c : cases) check(s, c);
        Random rnd = new Random(20);
        int[] los = {-20, -20, -50};
        int[] his = {20, 5, -1};  // 有一部分全是负数的数组
        for (int round = 0; round < 500; round++) {
            int n = 1 + rnd.nextInt(30);
            int lo = los[rnd.nextInt(3)], hi = his[rnd.nextInt(3)];
            int[] nums = new int[n];
            for (int i = 0; i < n; i++) nums[i] = lo + rnd.nextInt(hi - lo + 1);
            check(s, nums);
        }
        System.out.println("OK");
    }
}
