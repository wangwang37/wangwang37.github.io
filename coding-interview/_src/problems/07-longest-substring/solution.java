import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        Set<Character> window = new HashSet<>();  // 窗口里有哪些字符
        int left = 0;  // 窗口左边界（包含）
        int best = 0;  // 目前见过的最长长度
        // right 是窗口右边界（包含），每轮往右扩张一格
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            // c 已经在窗口里 → 不断移出最左边的字符，直到旧的 c 被移走
            while (window.contains(c)) {
                window.remove(s.charAt(left));
                left++;
            }
            window.add(c);  // 现在没有重复了，把 c 放进窗口
            // 当前窗口是 s[left..right]，长度 right - left + 1
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        System.out.println(s.lengthOfLongestSubstring("abcabcbb"));  // 输出: 3
        System.out.println(s.lengthOfLongestSubstring("bbbbb"));     // 输出: 1
        System.out.println(s.lengthOfLongestSubstring("pwwkew"));    // 输出: 3
        System.out.println(s.lengthOfLongestSubstring("dvdf"));      // 输出: 3
        System.out.println(s.lengthOfLongestSubstring("abba"));      // 输出: 2
        System.out.println(s.lengthOfLongestSubstring(""));          // 输出: 0
    }
}
