import java.util.*;

class Solution {
    public int search(int[] nums, int target) {
        // 搜索区间是闭区间 [left, right]，两头的元素都还没排除
        int left = 0, right = nums.length - 1;
        // 用 <=：left == right 时区间里还剩 1 个元素，也要检查
        while (left <= right) {
            // 不写 (left + right) / 2：两个大数相加可能超出 int 范围
            int mid = left + (right - left) / 2;
            if (nums[mid] == target) {
                return mid;
            } else if (nums[mid] < target) {
                // 中间的数太小，答案只可能在 mid 右边；mid 已排除，+1
                left = mid + 1;
            } else {
                // 中间的数太大，答案只可能在 mid 左边；mid 已排除，-1
                right = mid - 1;
            }
        }
        // 区间空了（left > right）还没找到，说明不存在
        return -1;
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] nums = {-1, 0, 3, 5, 9, 12};
        System.out.println(s.search(nums, 9));              // 输出: 4
        System.out.println(s.search(nums, 2));              // 输出: -1
        System.out.println(s.search(nums, 0));              // 输出: 1
        System.out.println(s.search(new int[]{5}, 5));      // 输出: 0
        System.out.println(s.search(new int[]{5}, 3));      // 输出: -1
    }
}
