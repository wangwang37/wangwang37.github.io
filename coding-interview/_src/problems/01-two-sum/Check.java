import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    static boolean valid(int[] nums, int target, int[] ans) {
        return ans.length == 2 && ans[0] != ans[1] && nums[ans[0]] + nums[ans[1]] == target;
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        int[][] arrs = {{2, 7, 11, 15}, {3, 2, 4}, {3, 3}, {-1, -2, -3, -4, -5}, {0, 4, 3, 0}, {1, 5}};
        int[] targets = {9, 6, 6, -8, 0, 6};
        for (int k = 0; k < arrs.length; k++) {
            if (!valid(arrs[k], targets[k], s.twoSum(arrs[k].clone(), targets[k]))) {
                throw new AssertionError("失败: " + Arrays.toString(arrs[k]) + " target=" + targets[k]);
            }
        }
        Random rnd = new Random(1);
        for (int round = 0; round < 300; round++) {
            int n = 2 + rnd.nextInt(29);
            int[] nums = new int[n];
            for (int i = 0; i < n; i++) nums[i] = rnd.nextInt(101) - 50;
            int i = rnd.nextInt(n), j = rnd.nextInt(n);
            if (i == j) continue;
            int t = nums[i] + nums[j];
            if (!valid(nums, t, s.twoSum(nums.clone(), t))) {
                throw new AssertionError("失败: " + Arrays.toString(nums) + " target=" + t);
            }
        }
        System.out.println("OK");
    }
}
