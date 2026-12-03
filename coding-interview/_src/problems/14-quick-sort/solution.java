import java.util.*;

class Solution {
    private final Random rnd = new Random();  // 随机数生成器，用来挑基准

    public int[] sortArray(int[] nums) {
        // 对整个数组 nums[0..n-1] 做快排；原地排序，最后返回 nums 本身
        quickSort(nums, 0, nums.length - 1);
        return nums;
    }

    private void quickSort(int[] nums, int left, int right) {
        // 结束条件：区间里不到 2 个数（空的或只有 1 个），天然有序
        if (left >= right) {
            return;
        }
        // 分区：基准归位到下标 p，左边都比它小，右边都 >= 它
        int p = partition(nums, left, right);
        quickSort(nums, left, p - 1);   // 排基准左边那段
        quickSort(nums, p + 1, right);  // 排基准右边那段
    }

    private int partition(int[] nums, int left, int right) {
        // 1) 随机挑基准，换到最右边；nextInt(k) 返回 0 到 k-1 之间的数
        int r = left + rnd.nextInt(right - left + 1);
        swap(nums, r, right);
        int pivot = nums[right];
        // 2) i 是「小于区」的边界：nums[left..i-1] 都 < pivot
        int i = left;
        for (int j = left; j < right; j++) {  // j 从 left 扫到 right-1
            if (nums[j] < pivot) {
                // 小的数换到边界处，边界右移一格
                swap(nums, i, j);
                i++;
            }
        }
        // 3) 扫完了：把基准从最右边换到边界 i，它就归位了
        swap(nums, i, right);
        return i;
    }

    // 交换数组里两个位置的值（Java 没有 Python 那种 a, b = b, a）
    private void swap(int[] nums, int a, int b) {
        int tmp = nums[a];
        nums[a] = nums[b];
        nums[b] = tmp;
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
        int[] c = s.sortArray(new int[]{6, 3, 8, 5, 2, 7, 4});
        System.out.println(Arrays.toString(c));  // 输出: [2, 3, 4, 5, 6, 7, 8]
    }
}
