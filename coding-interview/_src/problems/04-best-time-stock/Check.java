import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    static int reference(int[] prices) {
        int best = 0;
        for (int i = 0; i < prices.length; i++)
            for (int j = i + 1; j < prices.length; j++)
                best = Math.max(best, prices[j] - prices[i]);
        return best;
    }

    static void check(Solution s, int[] prices) {
        int got = s.maxProfit(prices.clone());
        int want = reference(prices);
        if (got != want) {
            throw new AssertionError("失败: " + Arrays.toString(prices) + " 期望 " + want + " 得到 " + got);
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        int[][] cases = {
            {7, 1, 5, 3, 6, 4}, {7, 6, 4, 3, 1}, {1}, {2, 1}, {1, 2}, {3, 3, 3},
            {3, 8, 1, 4}, {2, 4, 1}, {1, 2, 3, 4, 5}, {0, 10000}, {10000, 0, 10000},
            {2, 1, 2, 1, 0, 1, 2},
        };
        for (int[] c : cases) check(s, c);
        Random rnd = new Random(4);
        for (int round = 0; round < 500; round++) {
            int[] prices = new int[1 + rnd.nextInt(40)];
            for (int i = 0; i < prices.length; i++) prices[i] = rnd.nextInt(51);
            check(s, prices);
        }
        System.out.println("OK");
    }
}
