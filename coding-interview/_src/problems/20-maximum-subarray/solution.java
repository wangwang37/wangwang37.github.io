import java.util.*;

class Solution {
    public int maxSubArray(int[] nums) {
        // cur：以当前这个数结尾的子数组，最大的和（就是 dp[i]）
        // best：到目前为止见过的最大子数组和
        // 都用 nums[0] 开头：不能用 0，否则全是负数时会算错
        int cur = nums[0];
        int best = nums[0];
        for (int i = 1; i < nums.length; i++) {
            // 前面攒下的 cur 如果是负数，接上它只会拖后腿，
            // 不如扔掉，从 nums[i] 重新开始
            cur = Math.max(cur + nums[i], nums[i]);
            best = Math.max(best, cur);  // 随时记下最好成绩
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
        int[] b = {1};
        System.out.println(s.maxSubArray(b));  // 输出: 1
        int[] c = {5, 4, -1, 7, 8};
        System.out.println(s.maxSubArray(c));  // 输出: 23
        int[] d = {-3, -1, -2};
        System.out.println(s.maxSubArray(d));  // 输出: -1
    }
}
