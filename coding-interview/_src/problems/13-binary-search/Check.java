import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    static int ref(int[] nums, int target) {
        for (int i = 0; i < nums.length; i++) if (nums[i] == target) return i;
        return -1;
    }

    static void expect(Solution s, int[] nums, int target) {
        int want = ref(nums, target);
        int got = s.search(nums.clone(), target);
        if (got != want) {
            throw new AssertionError("失败: " + Arrays.toString(nums) + " target=" + target
                    + " 期望 " + want + " 实际 " + got);
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        int[] base = {-1, 0, 3, 5, 9, 12};
        for (int t : new int[]{9, 2, 0, -1, 12, 13, -5}) expect(s, base, t);
        for (int t : new int[]{5, 3, 7}) expect(s, new int[]{5}, t);
        for (int t : new int[]{1, 3, 2, 0, 4}) expect(s, new int[]{1, 3}, t);
        int[] extreme = {Integer.MIN_VALUE, 0, Integer.MAX_VALUE};
        for (int t : new int[]{Integer.MIN_VALUE, 0, Integer.MAX_VALUE, 1, -1}) expect(s, extreme, t);

        Random rnd = new Random(13);
        for (int round = 0; round < 1500; round++) {
            int n = 1 + rnd.nextInt(40);
            TreeSet<Integer> set = new TreeSet<>();
            while (set.size() < n) set.add(rnd.nextInt(400) - 200);
            int[] nums = new int[n];
            int k = 0;
            for (int v : set) nums[k++] = v;
            int t = rnd.nextDouble() < 0.6 ? nums[rnd.nextInt(n)] : rnd.nextInt(421) - 210;
            expect(s, nums, t);
        }

        int[] evens = new int[1000];
        for (int i = 0; i < 1000; i++) evens[i] = 2 * i;
        for (int i = 0; i < 1000; i++) {
            if (s.search(evens, 2 * i) != i) throw new AssertionError("失败: 查找 " + 2 * i);
            if (s.search(evens, 2 * i + 1) != -1) throw new AssertionError("失败: 查找 " + (2 * i + 1));
        }
        if (s.search(evens, -1) != -1) throw new AssertionError("失败: 查找 -1");
        System.out.println("OK");
    }
}
