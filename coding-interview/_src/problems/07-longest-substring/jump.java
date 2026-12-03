import java.util.*;

class Solution {
    public int lengthOfLongestSubstring(String s) {
        // 哈希表：字符 -> 它最后一次出现的下标
        Map<Character, Integer> last = new HashMap<>();
        int left = 0;  // 窗口左边界（包含）
        int best = 0;
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            if (last.containsKey(c)) {
                // 新左边界至少在旧位置的下一格；用 max 防止左边界往回退
                left = Math.max(left, last.get(c) + 1);
            }
            last.put(c, right);  // 更新 c 最后一次出现的位置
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
        System.out.println(s.lengthOfLongestSubstring("pwwkew"));    // 输出: 3
        System.out.println(s.lengthOfLongestSubstring("abba"));      // 输出: 2
    }
}
