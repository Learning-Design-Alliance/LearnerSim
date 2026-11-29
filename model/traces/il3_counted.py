# IL3's counted run (item il3-null; registration reviews/2026-11-06-il3-counted-registration.md, route B).
# One truncated run of the base model (ov1b-base flags + patterns.HARNESS_IL3Q=1, IL3_NULL off) on one reserved counted
# seed, written SEALED under out/sealed/il3-counted/ (PROCESS 38). It is traces/il3_rig3.py's driver with two things
# fixed in code rather than by environment: the mode is "off" (no inert null) and the output directory is the sealed
# one. traces/il3_harness_fix.py is reused unchanged (its install() and run(); only its module-level OUT is pointed at
# the sealed directory). Refuses a seed outside the reservation and a seed whose output already exists.
#   OVERRIDE=<ov1b-base flags>,patterns.HARNESS_IL3Q=1 TAG=il3c-base python3 traces/il3_counted.py --seed S
#   python3 il3_credit.py --sealed il3-counted     # the scorer; opens the directory only after the review APPROVES
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "traces"))
import il3_harness_fix as H  # noqa: E402

GATE = "il3-counted"
SEEDS = (87, 88, 89, 90, 91)   # reserved in a working note not in this repository seeds line, 6 Nov 2026
TAG = "il3c-base"
FLAGS = ("patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1,patterns.HARNESS_P8REL=1,"
         "patterns.HARNESS_IAFM=1,patterns.HARNESS_OCCRT=1,patterns.HARNESS_IAFM_EXACT=1,patterns.HARNESS_IL3Q=1")
SEALED = HERE / "out" / "sealed" / GATE


def main():
    seed = int(sys.argv[sys.argv.index("--seed") + 1])
    if seed not in SEEDS:
        raise SystemExit(f"seed {seed} is not reserved for IL3's counted run ({SEEDS})")
    if os.environ.get("TAG") != TAG or os.environ.get("OVERRIDE") != FLAGS:
        raise SystemExit(f"TAG must be {TAG} and OVERRIDE the registered flags (ov1b-base + HARNESS_IL3Q=1)")
    out = SEALED / f"patterns-v7k-ee-{TAG}-seed{seed}.json"
    if out.exists():
        raise SystemExit(f"{out.name} exists: a counted seed runs once")
    SEALED.mkdir(parents=True, exist_ok=True)
    H.OUT = SEALED
    H.IL_KEYS = H.IL_KEYS + ["IL3q_high", "IL3q_low", "IL3q_D"]
    H.run("off", seed)


if __name__ == "__main__":
    main()
