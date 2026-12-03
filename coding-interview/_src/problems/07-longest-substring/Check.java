import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    // 参考实现：每个起点往右延伸，遇到重复就停（O(n²)，简单可靠）
    static int ref(String s) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            boolean[] seen = new boolean[128];
            int j = i;
            while (j < s.length() && !seen[s.charAt(j)]) {
                seen[s.charAt(j)] = true;
                j++;
            }
            best = Math.max(best, j - i);
        }
        return best;
    }

    static void expect(Solution s, String text, int want) {
        int got = s.lengthOfLongestSubstring(text);
        if (got != want) {
            throw new AssertionError("失败: \"" + text + "\" 期望 " + want + " 实际 " + got);
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        String[] texts = {"abcabcbb", "bbbbb", "pwwkew", "", " ", "a", "au", "dvdf", "abba",
                "tmmzuxt", "abcdef", "aab", "abca", "  ", "a b", "a1!a1!", "cdd",
                "abcdeafghij", "wobgrovw"};
        int[] wants = {3, 1, 3, 0, 1, 1, 2, 3, 2, 5, 6, 2, 3, 1, 3, 3, 2, 10, 6};
        for (int k = 0; k < texts.length; k++) expect(s, texts[k], wants[k]);

        Random rnd = new Random(7);
        String[] alphabets = {"ab", "abc", "abcd", "abcdefgh", "ab c1!", "xyzXYZ012 "};
        for (int round = 0; round < 600; round++) {
            String alpha = alphabets[rnd.nextInt(alphabets.length)];
            int n = rnd.nextInt(26);
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < n; i++) sb.append(alpha.charAt(rnd.nextInt(alpha.length())));
            String t = sb.toString();
            expect(s, t, ref(t));
        }
        StringBuilder all = new StringBuilder();
        for (char c = 32; c < 127; c++) all.append(c);
        for (int round = 0; round < 5; round++) {
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < 300; i++) sb.append(all.charAt(rnd.nextInt(all.length())));
            String t = sb.toString();
            expect(s, t, ref(t));
        }
        expect(s, all.toString().repeat(3), 95);
        System.out.println("OK");
    }
}
