import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        int n = s.length();
        int best = 0;
        for (int i = 0; i < n; i++) {          // 子串的起点 i
            for (int j = i; j < n; j++) {      // 子串的终点 j（包含）
                if (allUnique(s, i, j)) {
                    best = Math.max(best, j - i + 1);
                }
            }
        }
        return best;
    }

    // 检查 s[i..j] 里的字符是不是互不相同
    private boolean allUnique(String s, int i, int j) {
        Set<Character> seen = new HashSet<>();
        for (int k = i; k <= j; k++) {
            // add 返回 false 表示这个字符已经在集合里了，即有重复
            if (!seen.add(s.charAt(k))) {
                return false;
            }
        }
        return true;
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
    }
}
