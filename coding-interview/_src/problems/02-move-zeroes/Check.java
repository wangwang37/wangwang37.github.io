import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    static int[] expected(int[] nums) {
        int[] res = new int[nums.length];
        int k = 0;
        for (int x : nums) if (x != 0) res[k++] = x;
        return res;
    }

    static void check(Solution s, int[] nums) {
        int[] arr = nums.clone();
        s.moveZeroes(arr);  // 必须原地修改 arr 本身
        if (!Arrays.equals(arr, expected(nums))) {
            throw new AssertionError("失败: " + Arrays.toString(nums) + " 得到 " + Arrays.toString(arr));
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        int[][] cases = {
            {0, 1, 0, 3, 12}, {0}, {1}, {0, 0, 0}, {1, 2, 3}, {0, 0, 1}, {1, 0, 0},
            {4, 2, 0, 0, 5}, {-1, 0, -2, 0, 0, 3}, {0, -5}, {2, 1}, {0, 0, 0, 7},
            {Integer.MAX_VALUE, 0, Integer.MIN_VALUE},
        };
        for (int[] c : cases) check(s, c);
        Random rnd = new Random(2);
        for (int round = 0; round < 500; round++) {
            int n = 1 + rnd.nextInt(30);
            int[] nums = new int[n];
            for (int i = 0; i < n; i++) {
                nums[i] = rnd.nextInt(3) < 2 ? 0 : rnd.nextInt(19) - 9;
            }
            check(s, nums);
        }
        System.out.println("OK");
    }
}
