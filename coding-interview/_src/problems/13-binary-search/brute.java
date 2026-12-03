import java.util.*;

class Solution {
    public int search(int[] nums, int target) {
        // 从头到尾一个个看，完全没用到「有序」这个条件
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] == target) {
                return i;
            }
        }
        return -1;
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] nums = {-1, 0, 3, 5, 9, 12};
        System.out.println(s.search(nums, 9));  // 输出: 4
        System.out.println(s.search(nums, 2));  // 输出: -1
    }
}
