import java.util.*;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        // seen：记录「已经见过的数字 -> 它的下标」
        Map<Integer, Integer> seen = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            int need = target - nums[i];  // 和 nums[i] 配对的「另一半」
            // 先查：另一半之前出现过吗？
            if (seen.containsKey(need)) {
                return new int[]{seen.get(need), i};
            }
            // 再存：没找到，就把自己登记进去
            seen.put(nums[i], i);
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
        int[] c = s.twoSum(new int[]{3, 3}, 6);
        System.out.println(Arrays.toString(c));  // 输出: [0, 1]
    }
}
