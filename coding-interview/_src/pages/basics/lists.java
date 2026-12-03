import java.util.*;

public class Main {
    public static void main(String[] args) {
        // 数组：创建后长度固定
        int[] nums = {5, 2, 8};
        System.out.println(nums.length);  // 输出: 3
        System.out.println(nums[0] + " " + nums[nums.length - 1]);
        // 输出: 5 8
        int[] zeros = new int[4];  // 默认全是 0
        // 输出: [0, 0, 0, 0]
        System.out.println(Arrays.toString(zeros));
        Arrays.sort(nums);  // 原地排序
        System.out.println(Arrays.toString(nums));  // 输出: [2, 5, 8]

        // ArrayList：长度可变，相当于 Python 的 list
        List<Integer> list = new ArrayList<>();
        list.add(5);
        list.add(2);
        list.set(1, 7);  // 把下标 1 改成 7
        System.out.println(list.get(1) + " " + list.size());
        // 输出: 7 2
        System.out.println(list);  // 输出: [5, 7]

        // 遍历数组的两种方式
        for (int i = 0; i < nums.length; i++) { /* 用 nums[i] */ }
        for (int x : nums) { /* 直接用 x */ }

        // Java 没有 a, b = b, a，交换要借助临时变量
        int a = 1, b = 2;
        int tmp = a;
        a = b;
        b = tmp;
        System.out.println(a + " " + b);  // 输出: 2 1

        // 两个 int 相除，结果还是 int（小数部分直接丢掉）
        System.out.println(7 / 2 + " " + 7 % 2 + " " + 7 / 2.0);
        // 输出: 3 1 3.5
        System.out.println(-7 / 2);  // 注意：Java 是向 0 取整
        // 输出: -3

        // 二维数组：2 行 3 列
        int[][] grid = new int[2][3];
        grid[0][0] = 9;
        // 输出: [[9, 0, 0], [0, 0, 0]]
        System.out.println(Arrays.deepToString(grid));
    }
}
