import java.util.*;

class Solution {
    public boolean isValid(String s) {
        // 映射表：右括号 -> 和它配对的左括号
        Map<Character, Character> pairs = new HashMap<>();
        pairs.put(')', '(');
        pairs.put(']', '[');
        pairs.put('}', '{');
        // 用 ArrayDeque 当栈：push 入栈，pop 出栈，peek 看栈顶
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (pairs.containsKey(c)) {
                // c 是右括号。先取出它需要的左括号（拆箱成 char）
                char need = pairs.get(c);
                // 失败 1：栈是空的；失败 2：栈顶不是需要的左括号
                // 注意顺序：必须先判断 isEmpty，空栈的 peek() 会返回 null
                if (stack.isEmpty() || stack.peek() != need) {
                    return false;
                }
                stack.pop();  // 配对成功，把栈顶的左括号消掉
            } else {
                stack.push(c);  // 左括号：先压进栈里等着
            }
        }
        // 失败 3：读完了栈里还有左括号没被关上
        return stack.isEmpty();
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        Solution s = new Solution();
        System.out.println(s.isValid("()[]{}"));  // 输出: true
        System.out.println(s.isValid("{[()]}"));  // 输出: true
        System.out.println(s.isValid("(]"));      // 输出: false
        System.out.println(s.isValid("([)]"));    // 输出: false
        System.out.println(s.isValid(")("));      // 输出: false
        System.out.println(s.isValid("(("));      // 输出: false
    }
}
