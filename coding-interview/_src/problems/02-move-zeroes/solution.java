import java.util.*;

class Solution {
    public void moveZeroes(int[] nums) {
        // slow：下一个非零数应该放到的位置
        // （slow 左边的格子已经全是非零数，而且保持了原来的先后顺序）
        int slow = 0;
        // fast：从头到尾扫描每一个数
        for (int fast = 0; fast < nums.length; fast++) {
            if (nums[fast] != 0) {
                // 遇到非零数：和 slow 位置的数交换
                // Java 没有 a, b = b, a 的写法，要借一个临时变量
                int temp = nums[slow];
                nums[slow] = nums[fast];
                nums[fast] = temp;
                slow++;  // slow 这个位置放好了，往后挪一格
            }
            // 遇到 0：什么都不做，fast 继续往后走
        }
        // 返回类型是 void：直接修改传进来的数组，不用 return
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] nums = {0, 1, 0, 3, 12};
        s.moveZeroes(nums);  // 没有返回值，直接改的是 nums 本身
        System.out.println(Arrays.toString(nums));  // 输出: [1, 3, 12, 0, 0]
        int[] one = {0};
        s.moveZeroes(one);
        System.out.println(Arrays.toString(one));  // 输出: [0]
        int[] other = {4, 2, 0, 0, 5};
        s.moveZeroes(other);
        System.out.println(Arrays.toString(other));  // 输出: [4, 2, 5, 0, 0]
    }
}
