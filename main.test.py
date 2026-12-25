from main import ENTRY

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)

markers = [
    "[Company]",
    "[Small job]",
    "[Work handed in]",
    "[First score]",
    "[Work after fix]",
    "[Last score]",
]
positions = [ENTRY.index(m) for m in markers]
assert positions == sorted(positions), positions
assert ENTRY.endswith("\n")

print(f"ok: {len(ENTRY)} chars, parts in order")
