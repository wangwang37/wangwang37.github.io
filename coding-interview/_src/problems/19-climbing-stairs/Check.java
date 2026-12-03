// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
// 题目范围 1 <= n <= 45 全部测一遍（直接递归版在 Java 里全测完也只要几秒）
public class Check {
    public static void main(String[] args) {
        long[] ref = new long[46];
        ref[1] = 1;
        ref[2] = 2;
        for (int i = 3; i <= 45; i++) ref[i] = ref[i - 1] + ref[i - 2];
        for (int n = 1; n <= 45; n++) {
            int got = new Solution().climbStairs(n);
            if (got != ref[n]) {
                throw new AssertionError("失败: n=" + n + " 期望 " + ref[n] + " 得到 " + got);
            }
        }
        System.out.println("OK");
    }
}
