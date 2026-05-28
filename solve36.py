from itertools import permutations, product
from fractions import Fraction

TARGET = 36


def solve(nums):
    ops = ['+', '-', '*', '/']

    # 5 bracket structures for 4 numbers
    evals = [
        lambda a, b, c, d, o1, o2, o3: eval3(eval3(eval3(a, o1, b), o2, c), o3, d),
        lambda a, b, c, d, o1, o2, o3: eval3(eval3(a, o1, eval3(b, o2, c)), o3, d),
        lambda a, b, c, d, o1, o2, o3: eval3(eval3(a, o1, b), o2, eval3(c, o3, d)),
        lambda a, b, c, d, o1, o2, o3: eval3(a, o1, eval3(eval3(b, o2, c), o3, d)),
        lambda a, b, c, d, o1, o2, o3: eval3(a, o1, eval3(b, o2, eval3(c, o3, d))),
    ]

    fmts = [
        lambda a, b, c, d, o1, o2, o3: f"(({a} {o1} {b}) {o2} {c}) {o3} {d}",
        lambda a, b, c, d, o1, o2, o3: f"({a} {o1} ({b} {o2} {c})) {o3} {d}",
        lambda a, b, c, d, o1, o2, o3: f"({a} {o1} {b}) {o2} ({c} {o3} {d})",
        lambda a, b, c, d, o1, o2, o3: f"{a} {o1} (({b} {o2} {c}) {o3} {d})",
        lambda a, b, c, d, o1, o2, o3: f"{a} {o1} ({b} {o2} ({c} {o3} {d}))",
    ]

    for perm in permutations(nums):
        fracs = [Fraction(n) for n in perm]
        for o1, o2, o3 in product(ops, repeat=3):
            for i in range(5):
                try:
                    result = evals[i](*fracs, o1, o2, o3)
                    if result is not None and result == TARGET:
                        expr = fmts[i](*perm, o1, o2, o3)
                        expr = expr.replace('*', '×').replace('/', '÷')
                        return expr
                except ZeroDivisionError:
                    continue
    return None


def eval3(a, op, b):
    if a is None or b is None:
        return None
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            return None
        return Fraction(a, b)


if __name__ == '__main__':
    print('36点求解器（输入 Ctrl+C 退出）')
    while True:
        try:
            line = input('\n输入4个数字（空格分隔）: ').strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) != 4:
                print('请输入恰好 4 个数字')
                continue
            nums = [int(p) for p in parts]
            for n in nums:
                if not 1 <= n <= 18:
                    print(f'数字必须在 1～18 之间，得到 {n}')
                    break
            else:
                result = solve(nums)
                if result:
                    print(f'解法: {result} = 36')
                else:
                    print('无解')
        except ValueError:
            print('输入格式错误，请输入整数')
        except KeyboardInterrupt:
            print('\n退出')
            break
