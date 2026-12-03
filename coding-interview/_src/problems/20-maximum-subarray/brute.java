import java.util.*;

class Solution {
    public int maxSubArray(int[] nums) {
        int n = nums.length;
        int best = nums[0];  // 至少要选一个数，所以用 nums[0] 当初始值
        // 起点 start
        for (int start = 0; start < n; start++) {
            int total = 0;  // 从 start 加到 end 的和
            // 终点 end：从 start 开始往后，每次多加一个数
            for (int end = start; end < n; end++) {
                total += nums[end];  // 在上一个和的基础上加一个，不用重算
                if (total > best) {
                    best = total;
                }
            }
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
        int[] c = {-3, -1, -2};
        System.out.println(s.maxSubArray(c));  // 输出: -1
    }
}
