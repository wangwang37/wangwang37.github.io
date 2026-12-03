import java.util.*;

class MyQueue {
    private Deque<Integer> stack;   // 主栈：始终保持「栈顶就是队头」
    private Deque<Integer> helper;  // 辅助栈：倒腾的时候临时放一下

    public MyQueue() {
        stack = new ArrayDeque<>();
        helper = new ArrayDeque<>();
    }

    public void push(int x) {
        // 1. 把主栈的元素全部倒进辅助栈（顺序反过来）
        while (!stack.isEmpty()) {
            helper.push(stack.pop());
        }
        // 2. 新元素放进空的主栈，它就在最底下（队尾）
        stack.push(x);
        // 3. 再把辅助栈的元素全部倒回来，压在新元素上面
        while (!helper.isEmpty()) {
            stack.push(helper.pop());
        }
    }

    public int pop() {
        return stack.pop();  // 栈顶就是队头，直接取
    }

    public int peek() {
        return stack.peek();
    }

    public boolean empty() {
        return stack.isEmpty();
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        MyQueue q = new MyQueue();
        q.push(1);
        q.push(2);
        System.out.println(q.peek());   // 输出: 1
        System.out.println(q.pop());    // 输出: 1
        System.out.println(q.empty());  // 输出: false
    }
}
