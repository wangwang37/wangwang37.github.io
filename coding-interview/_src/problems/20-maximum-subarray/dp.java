import java.util.*;

class Solution {
    public int maxSubArray(int[] nums) {
        int n = nums.length;
        // dp[i]：「必须以 nums[i] 结尾」的子数组里，最大的和
        int[] dp = new int[n];
        dp[0] = nums[0];  // 以 nums[0] 结尾的子数组只有它自己
        for (int i = 1; i < n; i++) {
            // 二选一：接在「以 i-1 结尾的最好子数组」后面，
            // 或者不要前面的，从 nums[i] 自己重新开始
            dp[i] = Math.max(dp[i - 1] + nums[i], nums[i]);
        }
        // 最好的子数组可能在任何位置结尾，所以取整张表的最大值
        int best = dp[0];
        for (int i = 1; i < n; i++) {
            best = Math.max(best, dp[i]);
        }
        return best;
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] a = {-2, 1, -3, 4, -1, 2, 1, -5, 4};
        System.out.println(s.maxSubArray(a));  // 输出: 6
        int[] b = {5, 4, -1, 7, 8};
        System.out.println(s.maxSubArray(b));  // 输出: 23
        int[] c = {-3, -1, -2};
        System.out.println(s.maxSubArray(c));  // 输出: -1
    }
}
