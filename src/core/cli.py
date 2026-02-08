import sys

from core.calculator import Calculator
from core.statistics import mean, median


def parse_numbers(args: list[str]) -> list[float]:
    list_of_float = []
    for arg in args:
        list_of_float.append(float(arg))

    return list_of_float


def usage() -> str:
    return (
        'Usage:\n'
        '   python -m core.cli calc add --a n1 --b n2\n'
        '   python -m core.cli calc sub --a n1 --b n2\n'
        '   python -m core.cli calc mul --a n1 --b n2\n'
        '   python -m core.cli calc div --a n1 --b n2\n'
        '   python -m core.cli stats mean --nums n1 n2 n3 n...\n'
        '   python -m core.cli stats median --nums n1 n2 n3 n...\n'
        '\n'
        'Examples:\n'
        '   python -m core.cli calc add --a 1 --b 3\n'
        '   python -m core.cli stats median --nums 1 3 4 5\n'
    )


def fail(message: str, code: int = 2) -> int:
    print(message)
    print(usage())
    return code

# calc
#
# ["calc", "add", "--a", "2", "--b", "3"]
#    0       1      2     3     4     5
# stats
#    0         1        2      3
# ["stats", "mean", "--nums", "1", "2", "3"]
def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]  # Берём из командной строки, если в аргументах None

    if len(argv) == 0:
        return fail("Not enough arguments")
    if len(argv) < 2:
        return fail("Has not command")

    group = argv[0]
    command = argv[1]

    if group == 'calc':

        if command in ("add", "sub", "mul", "div"):

            args = argv[2:]

            if len(args) != 4:
                return fail("Not enough arguments" if len(args) < 4 else "Too many arguments")

            if args[0] != "--a" or args[2] != "--b":
                return fail("Bad format")

            a, b = float(args[1]), float(args[3])
            calc = Calculator()

            if command == "div":

                try:
                    print(calc.div(a, b))
                    return 0
                except ZeroDivisionError:
                    print("division by zero")
                    return 1

            operations = {"add": calc.add, "sub": calc.sub, "mul": calc.mul, }
            func = operations[command]
            print(func(a, b))
            return 0

        else:
            return fail(f"Unknown command: {command}")

    elif group == 'stats':

        if command in ("mean", "median"):

            args = argv[2:]

            if len(args) < 2:
                return fail("Not enough arguments")

            if args[0] != "--nums":
                return fail("Bad format")

            numbers = parse_numbers(args[1:])
            ops = {"mean": mean, "median": median}
            print(ops[command](numbers))
            return 0
        else:
            return fail(f"Unknown command: {command}")
    else:
        return fail(f"Unknown group: {group}")


if __name__ == "__main__":
    raise SystemExit(main())

