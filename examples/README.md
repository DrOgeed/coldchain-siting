# Example reports

Reports produced by `ccsite run` on `config/kenya_demo.yaml` for each stakeholder profile. The inputs are
synthetic, so these files show what the tool produces and how to read it. They say nothing about real sites.

| File | Command |
|---|---|
| demo_report_investor.md | `ccsite run --config config/kenya_demo.yaml --profile investor --mc 300 --sobol 64 --reopt 4 --pareto 4` |
| demo_report_startup.md | `ccsite run --config config/kenya_demo.yaml --profile startup --mc 200 --pareto 4` |
| demo_report_dfi.md | `ccsite run --config config/kenya_demo.yaml --profile dfi --mc 200 --pareto 4` |
| demo_report_government.md | `ccsite run --config config/kenya_demo.yaml --profile government --mc 200 --pareto 4` |

## Sourced Kenya data (v0.2)

`kenya_report_{investor,startup,dfi,government}.md` come from `ccsite run --config config/kenya.yaml --profile <name>
--mc 200 --pareto 4`. Inputs are sourced statistics plus labelled priors; read them as screening results.
