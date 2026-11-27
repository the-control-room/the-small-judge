"""The scale ledger: every figure the video says about size, with its source.

Inputs are constants copied from the sources named beside them. The kernel
line count is our own count and must be redone by count_kernel.py once the
Lean source is on disk; until then it is the figure from the research notes.

Usage: python scale.py
"""

PROOF_LINES = 17_374_215      # Rubinstein, mrubinst.github.io/grh-lean-verification
PROOF_FILES = 175_187         # same page
MATHLIB_LINES = 2_000_000     # same page: "Mathlib itself is about 2 million"
KERNEL_LINES = 8_071          # our count of src/kernel in Lean v4.33.1 (to be recounted)

# Reading-time assumption, shown on screen whenever the result is shown.
SECONDS_PER_LINE = 5
HOURS_PER_DAY = 8
WORKDAYS_PER_YEAR = 250

hours = PROOF_LINES * SECONDS_PER_LINE / 3600
days = hours / HOURS_PER_DAY
years = days / WORKDAYS_PER_YEAR

print(f"proof lines            {PROOF_LINES:>12,}")
print(f"proof files            {PROOF_FILES:>12,}")
print(f"kernel lines (ours)    {KERNEL_LINES:>12,}")
print(f"proof / kernel         {PROOF_LINES / KERNEL_LINES:>12,.0f} to 1")
print(f"proof / Mathlib        {PROOF_LINES / MATHLIB_LINES:>12.1f} to 1")
print(f"lines per file (mean)  {PROOF_LINES / PROOF_FILES:>12.1f}")
print(f"reading time           {hours:>12,.0f} hours")
print(f"                       {days:>12,.0f} eight-hour days")
print(f"                       {years:>12.1f} working years")
print(f"assumption: {SECONDS_PER_LINE} s per line, {HOURS_PER_DAY} h a day, "
      f"{WORKDAYS_PER_YEAR} days a year")
