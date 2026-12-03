import java.util.*;

class MyQueue {
    private Deque<Integer> inStack;   // 输入栈：新元素一律先放这里
    private Deque<Integer> outStack;  // 输出栈：取队头一律从这里取

    public MyQueue() {
        // 用 ArrayDeque 当栈，只用 push / pop / peek / isEmpty
        inStack = new ArrayDeque<>();
        outStack = new ArrayDeque<>();
    }

    public void push(int x) {
        inStack.push(x);  // 进队：直接压进输入栈，O(1)
    }

    public int pop() {
        transfer();  // 保证输出栈里有东西
        return outStack.pop();  // 输出栈的栈顶就是队头
    }

    public int peek() {
        transfer();
        return outStack.peek();  // 只看队头，不取走
    }

    public boolean empty() {
        // 两个栈都空，队列才是空的
        return inStack.isEmpty() && outStack.isEmpty();
    }

    // 只有输出栈空了，才把输入栈的元素「全部」倒过去
    // 倒过去之后顺序反转：最早进来的元素到了输出栈的栈顶
    private void transfer() {
        if (outStack.isEmpty()) {
            while (!inStack.isEmpty()) {
                outStack.push(inStack.pop());
            }
        }
    }
}

// ===== 以下是本地测试代码 =====
// 整段保存为 Main.java，运行：javac Main.java && java Main
public class Main {
    public static void main(String[] args) {
        // 按 LeetCode 示例的调用顺序：
        // push(1), push(2), peek(), pop(), empty()
        MyQueue q = new MyQueue();
        q.push(1);
        q.push(2);
        System.out.println(q.peek());   // 输出: 1
        System.out.println(q.pop());    // 输出: 1
        System.out.println(q.empty());  // 输出: false
        // 再多试几步：先进先出的顺序不会乱
        q.push(3);
        System.out.println(q.pop());    // 输出: 2
        System.out.println(q.peek());   // 输出: 3
        System.out.println(q.pop());    // 输出: 3
        System.out.println(q.empty());  // 输出: true
    }
}
