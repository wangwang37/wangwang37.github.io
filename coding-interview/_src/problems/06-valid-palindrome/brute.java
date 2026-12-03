import java.util.*;

class Solution {
    public boolean isPalindrome(String s) {
        // 第 1 步：只留下字母和数字，并统一转成小写
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (Character.isLetterOrDigit(c)) {
                sb.append(Character.toLowerCase(c));
            }
        }
        String cleaned = sb.toString();
        // 第 2 步：和反转后的自己比较
        // reverse() 会直接修改 StringBuilder 本身，所以新建一个再反转
        String reversed = new StringBuilder(cleaned).reverse().toString();
        // 比较字符串内容要用 equals，不能用 ==
        return cleaned.equals(reversed);
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        String text = "A man, a plan, a canal: Panama";
        System.out.println(s.isPalindrome(text));          // 输出: true
        System.out.println(s.isPalindrome("race a car"));  // 输出: false
        System.out.println(s.isPalindrome(" "));           // 输出: true
    }
}
