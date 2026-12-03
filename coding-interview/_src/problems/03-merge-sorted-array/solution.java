import java.util.*;

class Solution {
    public void merge(int[] nums1, int m, int[] nums2, int n) {
        int i = m - 1;      // 指向 nums1 里「有效部分」的最后一个数
        int j = n - 1;      // 指向 nums2 的最后一个数
        int k = m + n - 1;  // 指向 nums1 的最后一个格子：下一个要填的位置
        // 两边都还有数时：比较两个「当前最大」，大的放到 k
        while (i >= 0 && j >= 0) {
            if (nums1[i] > nums2[j]) {
                nums1[k] = nums1[i];
                i--;
            } else {
                nums1[k] = nums2[j];
                j--;
            }
            k--;  // 填好一个，k 往前挪
        }
        // 走到这里，至少有一边用完了。
        // 如果 nums2 还有剩，它们是最小的几个，依次搬到前面。
        // 如果剩的是 nums1，它们本来就在正确位置，不用管。
        while (j >= 0) {
            nums1[k] = nums2[j];
            j--;
            k--;
        }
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
        int[] b = {4, 5, 6, 0, 0, 0};
        s.merge(b, 3, new int[]{1, 2, 3}, 3);
        System.out.println(Arrays.toString(b));  // 输出: [1, 2, 3, 4, 5, 6]
        int[] c = {0};
        s.merge(c, 0, new int[]{1}, 1);
        System.out.println(Arrays.toString(c));  // 输出: [1]
    }
}
