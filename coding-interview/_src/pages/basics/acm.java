import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();            // 第一个数是 n
        int[] nums = new int[n];
        for (int i = 0; i < n; i++) {
            nums[i] = sc.nextInt();      // 接下来 n 个整数
        }
        long sum = 0;                    // 和可能很大，用 long
        for (int x : nums) {
            sum += x;
        }
        System.out.println(sum);
    }
}
