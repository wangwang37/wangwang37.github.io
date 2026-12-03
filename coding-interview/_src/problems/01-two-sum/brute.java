import java.util.*;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        int n = nums.length;
        // 第一个数：下标 i
        for (int i = 0; i < n; i++) {
            // 第二个数：只看 i 后面的
            for (int j = i + 1; j < n; j++) {
                if (nums[i] + nums[j] == target) {
                    return new int[]{i, j};
                }
            }
        }
        return new int[0];  // 题目保证有解，这行其实走不到
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] a = s.twoSum(new int[]{2, 7, 11, 15}, 9);
        System.out.println(Arrays.toString(a));  // 输出: [0, 1]
        int[] b = s.twoSum(new int[]{3, 2, 4}, 6);
        System.out.println(Arrays.toString(b));  // 输出: [1, 2]
    }
}
