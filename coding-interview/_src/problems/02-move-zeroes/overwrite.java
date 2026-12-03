import java.util.*;

class Solution {
    public void moveZeroes(int[] nums) {
        // 第一趟：把非零数依次「覆盖」到前面
        int slow = 0;  // 下一个非零数要写到的位置
        for (int fast = 0; fast < nums.length; fast++) {
            if (nums[fast] != 0) {
                nums[slow] = nums[fast];  // 直接覆盖，不交换
                slow++;
            }
        }
        // 第二趟：slow 及后面的位置全部改成 0
        for (int i = slow; i < nums.length; i++) {
            nums[i] = 0;
        }
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] nums = {0, 1, 0, 3, 12};
        s.moveZeroes(nums);
        System.out.println(Arrays.toString(nums));  // 输出: [1, 3, 12, 0, 0]
        int[] noZero = {1, 2, 3};
        s.moveZeroes(noZero);
        System.out.println(Arrays.toString(noZero));  // 输出: [1, 2, 3]
    }
}
