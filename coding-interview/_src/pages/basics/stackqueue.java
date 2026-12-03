import java.util.*;

public class Main {
    public static void main(String[] args) {
        // 栈：推荐用 ArrayDeque，当栈用时只用 push / pop / peek
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(1);  // 压栈
        stack.push(2);
        System.out.println(stack.peek());     // 输出: 2
        System.out.println(stack.pop());      // 输出: 2
        System.out.println(stack.isEmpty());  // 输出: false

        // 队列：也用 ArrayDeque，当队列用时只用 offer / poll / peek
        Queue<Integer> queue = new ArrayDeque<>();
        queue.offer(1);  // 从队尾进
        queue.offer(2);
        System.out.println(queue.poll());  // 从队头出
        // 输出: 1
        System.out.println(queue.peek());  // 看一眼队头
        // 输出: 2
        System.out.println(queue.size());  // 输出: 1
    }
}
