"""Count the lines of Lean's kernel source.

Usage: python count_kernel.py <path to lean4 checkout>/src/kernel

Counts every .cpp and .h file in the folder: total lines and non-blank lines.
The folder is the C++ kernel of the official Lean 4 release. It is not the
whole trusted base: the compiler that builds it, the runtime and the big
number library sit underneath it.
"""
import sys
from pathlib import Path

root = Path(sys.argv[1])
rows = []
for path in sorted(root.rglob("*")):
    if path.suffix in (".cpp", ".h"):
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        rows.append((path.name, len(lines), sum(1 for l in lines if l.strip())))

for name, total, nonblank in sorted(rows, key=lambda r: -r[1]):
    print(f"{name:32s} {total:6d} {nonblank:6d}")
print(f"{'files':32s} {len(rows):6d}")
print(f"{'total lines':32s} {sum(r[1] for r in rows):6d}")
print(f"{'non-blank lines':32s} {sum(r[2] for r in rows):6d}")
