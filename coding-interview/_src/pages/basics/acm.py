import sys


def main():
    # 一次性读入全部输入，按空白（空格、换行）切开
    data = sys.stdin.read().split()
    n = int(data[0])                       # 第一个数是 n
    nums = list(map(int, data[1:1 + n]))   # 接下来 n 个整数
    print(sum(nums))


if __name__ == "__main__":
    main()
