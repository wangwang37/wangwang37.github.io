import java.util.*;

class Solution {
    public void moveZeroes(int[] nums) {
        // 新建一个同样长度的数组。Java 新建的 int 数组默认全是 0，
        // 所以只要把非零数按顺序填到前面，后面自然就是 0
        int[] result = new int[nums.length];
        int pos = 0;  // 下一个非零数要填到 result 的哪个位置
        for (int x : nums) {
            if (x != 0) {
                result[pos] = x;
                pos++;
            }
        }
        // 一个个抄回 nums。注意不能写 nums = result（见下方讲解）
        for (int i = 0; i < nums.length; i++) {
            nums[i] = result[i];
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
        int[] one = {0};
        s.moveZeroes(one);
        System.out.println(Arrays.toString(one));  // 输出: [0]
    }
}
