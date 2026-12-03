import java.util.*;

class Solution {
    public boolean isValid(String s) {
        while (true) {
            // 把所有紧挨着的成对括号删掉（替换成空字符串）
            String next = s.replace("()", "")
                           .replace("[]", "")
                           .replace("{}", "");
            // 字符串比较内容要用 equals，不能用 ==
            if (next.equals(s)) {
                break;  // 一个都没删掉，说明删不动了
            }
            s = next;
        }
        // 全部删光 → 有效；还剩东西 → 无效
        return s.isEmpty();
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        System.out.println(s.isValid("{[()]}"));  // 输出: true
        System.out.println(s.isValid("([)]"));    // 输出: false
        System.out.println(s.isValid("(("));      // 输出: false
    }
}
