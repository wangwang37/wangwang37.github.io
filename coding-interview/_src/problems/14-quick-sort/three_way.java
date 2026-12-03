import java.util.*;

class Solution {
    private final Random rnd = new Random();

    public int[] sortArray(int[] nums) {
        quickSort(nums, 0, nums.length - 1);
        return nums;
    }

    private void quickSort(int[] nums, int left, int right) {
        if (left >= right) {
            return;
        }
        // 随机挑一个基准（这里只要它的值，不用先换位置）
        int pivot = nums[left + rnd.nextInt(right - left + 1)];
        // 把区间分成四段（「荷兰国旗」分法）：
        //   nums[left..lt-1]   < pivot
        //   nums[lt..i-1]      == pivot
        //   nums[i..gt]        还没看过
        //   nums[gt+1..right]  > pivot
        int lt = left, i = left, gt = right;
        while (i <= gt) {
            if (nums[i] < pivot) {
                // 换到「小于区」末尾；换回来的是看过的数，i 可以前进
                swap(nums, lt, i);
                lt++;
                i++;
            } else if (nums[i] > pivot) {
                // 换到「大于区」前面；换回来的数还没看过，所以 i 不动
                swap(nums, i, gt);
                gt--;
            } else {
                i++;  // 等于基准：留在中间，直接看下一个
            }
        }
        // 中间 nums[lt..gt] 全等于 pivot，已经归位，只需递归两边
        quickSort(nums, left, lt - 1);
        quickSort(nums, gt + 1, right);
    }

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
        int[] c = s.sortArray(new int[]{2, 2, 1, 2, 3, 2, 2});
        System.out.println(Arrays.toString(c));  // 输出: [1, 2, 2, 2, 2, 2, 3]
    }
}
