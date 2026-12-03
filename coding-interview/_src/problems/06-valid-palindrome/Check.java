import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    static boolean isAsciiAlnum(char c) {
        return (c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') || (c >= '0' && c <= '9');
    }

    // 参考实现：只认 ASCII 的字母数字，过滤后和反转比较
    static boolean ref(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (isAsciiAlnum(c)) sb.append(Character.toLowerCase(c));
        }
        String a = sb.toString();
        return a.equals(sb.reverse().toString());
    }

    static void expect(Solution s, String text, boolean want) {
        boolean got = s.isPalindrome(text);
        if (got != want) {
            throw new AssertionError("失败: \"" + text + "\" 期望 " + want + " 实际 " + got);
        }
    }

    static String randomFrom(Random rnd, String alphabet, int n) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) sb.append(alphabet.charAt(rnd.nextInt(alphabet.length())));
        return sb.toString();
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        String[] trueCases = {"A man, a plan, a canal: Panama", " ", "", ".,", "a", "aA",
                "Race car!", "No 'x' in Nixon", "!!!a!!!", "a.", ".a", "1b1", "12321",
                "123 21", "Aa,aA"};
        String[] falseCases = {"race a car", "0P", "ab", "a.b", "1 2 3 4", ",,,,a,,,,b"};
        for (String t : trueCases) expect(s, t, true);
        for (String t : falseCases) expect(s, t, false);

        Random rnd = new Random(6);
        StringBuilder printable = new StringBuilder();
        for (char c = 32; c < 127; c++) printable.append(c);
        for (int round = 0; round < 500; round++) {
            String t = randomFrom(rnd, "aAbB01 ,.:!'", rnd.nextInt(21));
            expect(s, t, ref(t));
        }
        for (int round = 0; round < 300; round++) {
            String t = randomFrom(rnd, printable.toString(), rnd.nextInt(21));
            expect(s, t, ref(t));
        }
        for (int round = 0; round < 300; round++) {
            String half = randomFrom(rnd, "abcXYZ019", rnd.nextInt(9));
            String mid = rnd.nextBoolean() ? "" : randomFrom(rnd, "pQ7", 1);
            String core = half + mid + new StringBuilder(half).reverse();
            StringBuilder out = new StringBuilder();
            for (char c : core.toCharArray()) {
                while (rnd.nextDouble() < 0.3) out.append(randomFrom(rnd, " ,.:;!?'-", 1));
                out.append(rnd.nextBoolean() ? Character.toUpperCase(c) : Character.toLowerCase(c));
            }
            expect(s, out.toString(), true);
        }
        String big = "ab".repeat(50000);
        expect(s, big + new StringBuilder(big).reverse(), true);
        expect(s, big + "c" + big, false);
        System.out.println("OK");
    }
}
