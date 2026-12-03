public class Main {
    static int factorial(int n) {
        // ① 递归出口：最小的情况直接给答案，不再往下调用
        if (n <= 1) {
            return 1;
        }
        // ② 把问题缩小一点，并「相信」factorial(n - 1) 能算对
        // ③ 用小问题的答案拼出大问题的答案
        return n * factorial(n - 1);
    }

    public static void main(String[] args) {
        System.out.println(factorial(5));  // 输出: 120
        System.out.println(factorial(1));  // 输出: 1
    }
}
