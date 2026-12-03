import java.util.*;

class Solution {
    public int maxProfit(int[] prices) {
        int minPrice = prices[0];  // 到今天为止见过的最低价
        int maxProfit = 0;         // 最大利润；一次都不交易就是 0
        // 增强 for 循环：依次取出每一天的价格
        for (int price : prices) {
            // 1. 更新最低价：今天如果更便宜，就记下来当「买入候选」
            if (price < minPrice) {
                minPrice = price;
            }
            // 2. 假设今天卖出，买入价取「之前的最低价」，能赚多少？
            int profit = price - minPrice;
            // 3. 比历史最好成绩高，就更新
            if (profit > maxProfit) {
                maxProfit = profit;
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
        int[] c = {3, 8, 1, 4};
        System.out.println(s.maxProfit(c));  // 输出: 5
    }
}
