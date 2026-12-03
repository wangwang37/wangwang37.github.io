import java.util.*;

class Solution {
    public int climbStairs(int n) {
        if (n <= 2) {
            return n;  // 1 阶 1 种，2 阶 2 种
        }
        // dp[i] 只依赖前两个数，所以不用整张表，只记两个变量：
        int prevPrev = 1;  // 相当于 dp[i-2]，一开始是 dp[1]
        int prev = 2;      // 相当于 dp[i-1]，一开始是 dp[2]
        for (int i = 3; i <= n; i++) {
            int cur = prev + prevPrev;  // dp[i] = dp[i-1] + dp[i-2]
            // 两个变量整体往前挪一格，为算 dp[i+1] 做准备
            // 顺序不能反：先把旧的 prev 交给 prevPrev，再更新 prev
            prevPrev = prev;
            prev = cur;
        }
        return prev;  // 循环结束时，prev 就是 dp[n]
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        System.out.println(s.climbStairs(1));   // 输出: 1
        System.out.println(s.climbStairs(2));   // 输出: 2
        System.out.println(s.climbStairs(3));   // 输出: 3
        System.out.println(s.climbStairs(5));   // 输出: 8
        System.out.println(s.climbStairs(45));  // 输出: 1836311903
    }
}
