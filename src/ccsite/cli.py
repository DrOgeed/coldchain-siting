"""Command line interface.

    ccsite run --config config/kenya_demo.yaml --profile investor --mc 300 --out outputs/investor
    ccsite profiles --config config/kenya_demo.yaml
"""
from __future__ import annotations

import argparse
import sys

from .config import load_config
from .pipeline import RunOptions, run, write_outputs


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="ccsite", description="Cold chain hub siting decision support")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="run the full model for one stakeholder profile")
    r.add_argument("--config", required=True)
    r.add_argument("--profile", required=True)
    r.add_argument("--mc", type=int, default=0, help="Monte Carlo draws (0 to skip)")
    r.add_argument("--sobol", type=int, default=0, help="Sobol base sample size, e.g. 64 (0 to skip)")
    r.add_argument("--reopt", type=int, default=0, help="scenarios for re-optimisation robustness (0 to skip)")
    r.add_argument("--pareto", type=int, default=0, help="points on the return-impact frontier (0 to skip)")
    r.add_argument("--time-limit", type=float, default=300.0, help="solver time limit per solve, seconds")
    r.add_argument("--no-repair", action="store_true",
                   help="keep units that fall below break-even in the behavioural check (default: drop them)")
    r.add_argument("--out", default="outputs/run")
    p = sub.add_parser("profiles", help="list stakeholder profiles in a config")
    p.add_argument("--config", required=True)
    a = ap.parse_args(argv)
    if a.cmd == "profiles":
        cfg = load_config(a.config)
        for k, v in cfg.profiles.items():
            print(f"{k:12s} objective={v.objective:8s} rate={v.discount_rate:.0%} grant={v.grant_share_of_capex:.0%}")
        return 0
    opts = RunOptions(profile=a.profile, mc_draws=a.mc, sobol_base=a.sobol, reopt_scenarios=a.reopt,
                      pareto_points=a.pareto, time_limit=a.time_limit, behavioural_repair=not a.no_repair)
    res = run(a.config, opts)
    out = write_outputs(res, a.out)
    print(f"Wrote outputs to {out}")
    for w in res.warnings:
        print(f"WARNING: {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
