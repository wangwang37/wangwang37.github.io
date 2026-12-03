import java.util.*;

class Solution {
    public int climbStairs(int n) {
        // 最简单的两种情况，直接知道答案（递归的「出口」）
        if (n == 1) {
            return 1;  // 1 阶：只有「迈 1 阶」这一种
        }
        if (n == 2) {
            return 2;  // 2 阶：「1 + 1」或者「直接迈 2 阶」
        }
        // 最后一步要么迈 1 阶（从第 n-1 阶上来），
        // 要么迈 2 阶（从第 n-2 阶上来），两类走法加起来
        return climbStairs(n - 1) + climbStairs(n - 2);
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
        // n = 45 要递归二十多亿次，Java 也要跑一秒多
    }
}
