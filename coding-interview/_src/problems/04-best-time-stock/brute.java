import java.util.*;

class Solution {
    public int maxProfit(int[] prices) {
        int n = prices.length;
        int maxProfit = 0;  // 不交易就是 0，所以从 0 开始
        // 第 i 天买入
        for (int i = 0; i < n; i++) {
            // 第 j 天卖出：必须在买入之后，所以 j 从 i + 1 开始
            for (int j = i + 1; j < n; j++) {
                int profit = prices[j] - prices[i];
                if (profit > maxProfit) {
                    maxProfit = profit;
                }
            }
        }
        return maxProfit;
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] a = {7, 1, 5, 3, 6, 4};
        System.out.println(s.maxProfit(a));  // 输出: 5
        int[] b = {7, 6, 4, 3, 1};
        System.out.println(s.maxProfit(b));  // 输出: 0
    }
}
