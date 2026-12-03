public class Main {
    public static void main(String[] args) {
        String s = "Hello, World";
        // 字符串长度是 length()，数组长度是 length（没有括号）
        System.out.println(s.length() + " " + s.charAt(0));
        // 输出: 12 H
        System.out.println(s.toLowerCase());  // 输出: hello, world
        // 取下标 [0, 5) 的子串
        System.out.println(s.substring(0, 5));  // 输出: Hello
        boolean a = Character.isLetterOrDigit('a');
        boolean b = Character.isLetterOrDigit(',');
        System.out.println(a + " " + b);  // 输出: true false

        for (char ch : "abc".toCharArray()) {  // 逐个字符遍历
            System.out.print(ch + " ");        // print 不换行
        }
        System.out.println();  // 输出: a b c

        // 字符串不能修改；要拼接很多次时用 StringBuilder
        StringBuilder sb = new StringBuilder();
        sb.append("a").append("b").append("c");
        System.out.println(sb.reverse().toString());  // 输出: cba
        System.out.println('b' - 'a');  // char 可以直接做减法
        // 输出: 1

        // 比较字符串内容必须用 equals，== 比较的是「是不是同一个对象」
        String x = new String("hi");
        System.out.println(x.equals("hi") + " " + (x == "hi"));
        // 输出: true false
    }
}
