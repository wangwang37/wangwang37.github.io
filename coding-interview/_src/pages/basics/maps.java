import java.util.*;

public class Main {
    public static void main(String[] args) {
        // HashMap：键 -> 值。尖括号里写 Integer，不能写 int
        Map<String, Integer> ages = new HashMap<>();
        ages.put("tom", 18);
        ages.put("amy", 20);  // 新增或修改都用 put
        System.out.println(ages.get("tom"));  // 输出: 18
        System.out.println(ages.containsKey("amy"));  // 输出: true
        // 键不存在时返回默认值 0
        System.out.println(ages.getOrDefault("bob", 0));  // 输出: 0
        // 遍历所有键值对（HashMap 不保证顺序）
        for (Map.Entry<String, Integer> e : ages.entrySet()) {
            String k = e.getKey();
            int v = e.getValue();
        }

        // 计数的常见写法
        Map<Character, Integer> count = new HashMap<>();
        for (char ch : "abca".toCharArray()) {
            count.put(ch, count.getOrDefault(ch, 0) + 1);
        }
        System.out.println(count.get('a'));  // 输出: 2

        // HashSet：只关心「有没有」，自动去重
        Set<Integer> seen = new HashSet<>();
        seen.add(3);
        seen.add(3);  // 重复添加没有效果
        System.out.println(seen.size() + " " + seen.contains(3));
        // 输出: 1 true
        seen.remove(3);
        System.out.println(seen.isEmpty());  // 输出: true
    }
}
