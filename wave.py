import argparse, csv, math

p = argparse.ArgumentParser(description="Estimate sequential cutover batches in minutes")
p.add_argument("file")
for key in ("window", "other", "reserve"):
    p.add_argument("--" + key, type=float, required=True)
a = p.parse_args()
if not all(math.isfinite(t) and t >= 0 for t in [a.window, a.other, a.reserve]):
    p.error("Use finite, nonnegative minutes")
batches, seen = {}, set()
with open(a.file, newline="") as f:
    for r in csv.DictReader(f):
        batch, vm = r["batch"].strip(), r["vm"].strip()
        size, rate = float(r["delta_gib"]), float(r["mib_s"])
        if not batch or not vm or vm in seen or not (0 <= size < math.inf and 0 < rate < math.inf):
            p.error("Use unique VMs, batch IDs, nonnegative deltas and positive rates")
        seen.add(vm)
        batches[batch] = max(batches.get(batch, 0), size * 1024 / rate / 60)
if not batches:
    p.error("No VMs supplied")
for batch, duration in batches.items():
    print(f"Batch {batch}   {duration:.2f} min copy + {a.other:g} min overhead")
total = sum(batches.values()) + len(batches) * a.other + a.reserve
print(f"Total {total:.2f} min   |   Margin {a.window-total:+.2f} min")
raise SystemExit(2 if total > a.window else 0)
