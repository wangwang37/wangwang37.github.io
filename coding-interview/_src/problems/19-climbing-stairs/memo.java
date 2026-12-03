import java.util.*;

class Solution {
    public int climbStairs(int n) {
        // 备忘录：memo[i] 记录「爬到第 i 阶有几种走法」
        // new 出来的 int 数组默认全是 0，正好表示「还没算过」
        int[] memo = new int[n + 1];
        return ways(n, memo);
    }

    private int ways(int i, int[] memo) {
        if (i == 1) {
            return 1;
        }
        if (i == 2) {
            return 2;
        }
        // 算过了：直接查备忘录，不再往下递归
        if (memo[i] != 0) {
            return memo[i];
        }
        // 没算过：照常递归，算完先记进备忘录，再返回
        memo[i] = ways(i - 1, memo) + ways(i - 2, memo);
        return memo[i];
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        System.out.println(s.climbStairs(2));   // 输出: 2
        System.out.println(s.climbStairs(3));   // 输出: 3
        System.out.println(s.climbStairs(5));   // 输出: 8
        System.out.println(s.climbStairs(10));  // 输出: 89
        System.out.println(s.climbStairs(45));  // 输出: 1836311903
    }
}
