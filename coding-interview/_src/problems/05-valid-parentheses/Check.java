import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    // 参考实现：最朴素的栈写法
    static boolean ref(String s) {
        StringBuilder st = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{') {
                st.append(c);
            } else {
                if (st.length() == 0) return false;
                char top = st.charAt(st.length() - 1);
                st.deleteCharAt(st.length() - 1);
                if ((c == ')' && top != '(') || (c == ']' && top != '[')
                        || (c == '}' && top != '{')) return false;
            }
        }
        return st.length() == 0;
    }

    static String genValid(Random rnd, int pairsLeft) {
        if (pairsLeft == 0) return "";
        String[] kinds = {"()", "[]", "{}"};
        String k = kinds[rnd.nextInt(3)];
        int inner = rnd.nextInt(pairsLeft);
        return k.charAt(0) + genValid(rnd, inner) + k.charAt(1)
                + genValid(rnd, pairsLeft - 1 - inner);
    }

    static void expect(Solution s, String text, boolean want) {
        boolean got = s.isValid(text);
        if (got != want) {
            throw new AssertionError("失败: \"" + text + "\" 期望 " + want + " 实际 " + got);
        }
    }

    public static void main(String[] args) {
        Solution s = new Solution();
        String[] trueCases = {"()", "()[]{}", "{[]}", "{[()]}", "([]{})",
                "()".repeat(50), "(".repeat(50) + ")".repeat(50),
                "([{".repeat(20) + "}])".repeat(20)};
        String[] falseCases = {"(]", "([)]", ")(", "((", "]", "(", "){", "(()",
                "())", "[({})](", "}{", "((((((((((", "([{".repeat(20) + ")]}".repeat(20)};
        for (String t : trueCases) expect(s, t, true);
        for (String t : falseCases) expect(s, t, false);

        Random rnd = new Random(5);
        String alphabet = "()[]{}";
        for (int round = 0; round < 400; round++) {
            int n = 1 + rnd.nextInt(16);
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < n; i++) sb.append(alphabet.charAt(rnd.nextInt(6)));
            String t = sb.toString();
            expect(s, t, ref(t));
        }
        for (int round = 0; round < 300; round++) {
            String t = genValid(rnd, 1 + rnd.nextInt(12));
            expect(s, t, true);
            int pos = rnd.nextInt(t.length());
            String broken = t.substring(0, pos) + alphabet.charAt(rnd.nextInt(6))
                    + t.substring(pos + 1);
            expect(s, broken, ref(broken));
            String shorter = t.substring(0, pos) + t.substring(pos + 1);
            expect(s, shorter, false);
        }
        String big = genValid(new Random(9), 2000);
        expect(s, big, true);
        expect(s, big + "(", false);
        System.out.println("OK");
    }
}
