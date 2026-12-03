import java.util.*;

class Solution {
    public void merge(int[] nums1, int m, int[] nums2, int n) {
        // 1. 把 nums2 的数抄到 nums1 后面那 n 个空位上
        for (int j = 0; j < n; j++) {
            nums1[m + j] = nums2[j];
        }
        // 2. 整体排个序。Arrays.sort 是原地排序，直接改 nums1
        Arrays.sort(nums1);
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] a = {1, 2, 3, 0, 0, 0};
        s.merge(a, 3, new int[]{2, 5, 6}, 3);
        System.out.println(Arrays.toString(a));  // 输出: [1, 2, 2, 3, 5, 6]
        int[] c = {0};
        s.merge(c, 0, new int[]{1}, 1);
        System.out.println(Arrays.toString(c));  // 输出: [1]
    }
}
