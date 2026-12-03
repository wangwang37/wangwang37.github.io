import java.util.*;

class Solution {
    public int[] sortArray(int[] nums) {
        // 对整个数组 nums[0..n-1] 做归并排序，排好后返回 nums 本身
        mergeSort(nums, 0, nums.length - 1);
        return nums;
    }

    private void mergeSort(int[] nums, int left, int right) {
        // 结束条件：区间里不到 2 个数（空的或只有 1 个），天然有序
        if (left >= right) {
            return;
        }
        // 从中间切开；这样写防止 left + right 太大溢出（见第 13 题）
        int mid = left + (right - left) / 2;
        mergeSort(nums, left, mid);       // 1) 先把左半边排好
        mergeSort(nums, mid + 1, right);  // 2) 再把右半边排好
        merge(nums, left, mid, right);    // 3) 合并两个有序半边
    }

    private void merge(int[] nums, int left, int mid, int right) {
        // 两个有序段：nums[left..mid] 和 nums[mid+1..right]
        int[] tmp = new int[right - left + 1];  // 临时数组，正好装下这一段
        int i = left;     // 指向左段当前的数
        int j = mid + 1;  // 指向右段当前的数
        int k = 0;        // tmp 里下一个要填的位置
        while (i <= mid && j <= right) {
            // 用 <=：两边相等时先拿左段的，相等元素保持原顺序（稳定）
            // k++ 的意思：先用 k 现在的值当下标，用完再把 k 加 1
            if (nums[i] <= nums[j]) {
                tmp[k++] = nums[i++];
            } else {
                tmp[k++] = nums[j++];
            }
        }
        // 有一段先拿完了；另一段剩下的本来就有序，按顺序接到后面
        while (i <= mid) {
            tmp[k++] = nums[i++];
        }
        while (j <= right) {
            tmp[k++] = nums[j++];
        }
        // 抄回原数组：tmp[0] 对应 nums[left]，所以下标要加上 left
        for (int t = 0; t < tmp.length; t++) {
            nums[left + t] = tmp[t];
        }
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] a = s.sortArray(new int[]{5, 2, 3, 1});
        System.out.println(Arrays.toString(a));  // 输出: [1, 2, 3, 5]
        int[] b = s.sortArray(new int[]{5, 1, 1, 2, 0, 0});
        System.out.println(Arrays.toString(b));  // 输出: [0, 0, 1, 1, 2, 5]
        int[] c = s.sortArray(new int[]{5, 2, 4, 7, 1, 3, 2, 6});
        // 输出: [1, 2, 2, 3, 4, 5, 6, 7]
        System.out.println(Arrays.toString(c));
    }
}
