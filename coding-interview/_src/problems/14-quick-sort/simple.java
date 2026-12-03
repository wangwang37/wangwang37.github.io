import java.util.*;

class Solution {
    private final Random rnd = new Random();  // 随机数生成器，用来挑基准

    public int[] sortArray(int[] nums) {
        // 先把 int[] 转成 List，方便「新建列表、拼接列表」
        List<Integer> list = new ArrayList<>();
        for (int x : nums) {
            list.add(x);
        }
        List<Integer> sorted = quickSort(list);
        // 再把排好的 List 转回 int[]
        int[] result = new int[nums.length];
        for (int k = 0; k < result.length; k++) {
            result[k] = sorted.get(k);
        }
        return result;
    }

    private List<Integer> quickSort(List<Integer> list) {
        // 结束条件：0 个或 1 个数，本来就是有序的，原样返回
        if (list.size() <= 1) {
            return list;
        }
        // 随便挑一个数当基准（为什么要「随机」挑，后面会讲）
        int pivot = list.get(rnd.nextInt(list.size()));
        List<Integer> less = new ArrayList<>();     // 小于基准
        List<Integer> equal = new ArrayList<>();    // 等于基准
        List<Integer> greater = new ArrayList<>();  // 大于基准
        for (int x : list) {
            if (x < pivot) {
                less.add(x);
            } else if (x == pivot) {
                equal.add(x);
            } else {
                greater.add(x);
            }
        }
        // 两堆各自递归排好，再按 小 + 等 + 大 拼起来
        List<Integer> result = new ArrayList<>();
        result.addAll(quickSort(less));
        result.addAll(equal);
        result.addAll(quickSort(greater));
        return result;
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
