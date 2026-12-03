import java.util.*;

// 隐藏测试：和 Main.java 一起编译后运行 java Check，失败会抛 AssertionError
public class Check {
    // 操作编码：0 = push(arg)，1 = pop，2 = peek，3 = empty
    static void runOps(List<int[]> ops) {
        MyQueue q = new MyQueue();
        ArrayDeque<Integer> ref = new ArrayDeque<>();  // 参考实现：真正的队列
        for (int step = 0; step < ops.size(); step++) {
            int op = ops.get(step)[0], arg = ops.get(step)[1];
            if (op == 0) {
                q.push(arg);
                ref.addLast(arg);
            } else if (op == 1) {
                int got = q.pop(), want = ref.pollFirst();
                if (got != want) throw new AssertionError("第 " + step + " 步 pop: 期望 " + want + " 实际 " + got);
            } else if (op == 2) {
                int got = q.peek(), want = ref.peekFirst();
                if (got != want) throw new AssertionError("第 " + step + " 步 peek: 期望 " + want + " 实际 " + got);
            } else {
                boolean got = q.empty(), want = ref.isEmpty();
                if (got != want) throw new AssertionError("第 " + step + " 步 empty: 期望 " + want + " 实际 " + got);
            }
        }
    }

    static int[] op(int code, int arg) {
        return new int[]{code, arg};
    }

    public static void main(String[] args) {
        // LeetCode 示例
        runOps(List.of(op(0, 1), op(0, 2), op(2, 0), op(1, 0), op(3, 0)));
        runOps(List.of(op(3, 0)));
        // 「输出栈不空时不能倒」的关键场景
        runOps(List.of(op(0, 1), op(0, 2), op(1, 0), op(0, 3), op(2, 0), op(1, 0), op(1, 0), op(3, 0)));

        Random rnd = new Random(12);
        for (int round = 0; round < 400; round++) {
            List<int[]> ops = new ArrayList<>();
            int size = 0;
            int len = 1 + rnd.nextInt(60);
            for (int k = 0; k < len; k++) {
                double r = rnd.nextDouble();
                if (size == 0 || r < 0.45) {
                    ops.add(op(0, rnd.nextInt(201) - 100));
                    size++;
                } else if (r < 0.7) {
                    ops.add(op(1, 0));
                    size--;
                } else if (r < 0.9) {
                    ops.add(op(2, 0));
                } else {
                    ops.add(op(3, 0));
                }
            }
            ops.add(op(3, 0));
            runOps(ops);
        }

        List<int[]> ops = new ArrayList<>();
        for (int i = 0; i < 1500; i++) ops.add(op(0, i));
        for (int i = 0; i < 1500; i++) {
            ops.add(op(1, 0));
            ops.add(op(0, 10000 + i));
            ops.add(op(2, 0));
        }
        for (int i = 0; i < 1500; i++) ops.add(op(1, 0));
        ops.add(op(3, 0));
        runOps(ops);
        System.out.println("OK");
    }
}
