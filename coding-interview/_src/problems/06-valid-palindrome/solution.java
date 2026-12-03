import java.util.*;

class Solution {
    public boolean isPalindrome(String s) {
        // 左指针从开头出发，右指针从末尾出发，向中间靠拢
        int left = 0, right = s.length() - 1;
        while (left < right) {
            // 左指针跳过非字母数字；也要判断 left < right，防止越界
            while (left < right
                    && !Character.isLetterOrDigit(s.charAt(left))) {
                left++;
            }
            // 右指针同理，从右往左跳过非字母数字
            while (left < right
                    && !Character.isLetterOrDigit(s.charAt(right))) {
                right--;
            }
            // 两个指针都停在字母或数字上了，统一转小写再比较
            char a = Character.toLowerCase(s.charAt(left));
            char b = Character.toLowerCase(s.charAt(right));
            if (a != b) {
                return false;
            }
            // 这一对没问题，两个指针各往中间走一步
            left++;
            right--;
        }
        return true;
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
        System.out.println(s.isPalindrome("Race car!"));   // 输出: true
        System.out.println(s.isPalindrome(" "));           // 输出: true
        System.out.println(s.isPalindrome(".,"));          // 输出: true
        System.out.println(s.isPalindrome("0P"));          // 输出: false
    }
}
