from pathlib import Path
from collections import Counter

DIR = Path(__file__).parent


def solve(data: str) -> str:
    c = Counter(data.splitlines())
    res = 1
    for (k, v) in c.most_common(3):
        res *= int(k)
    return str(res)


if __name__ == "__main__":
    data = (DIR / "input.txt").read_text()
    (DIR / "output.txt").write_text(str(solve(data)))
