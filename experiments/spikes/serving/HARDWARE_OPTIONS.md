# Hardware options: sources for the table in PROJECT.md 6.2

Pages read 2026-12-21. Status: C = read on an NVIDIA page; S = secondary (AWS page);
D = derived here from a confirmed system total, not a published per-GPU figure.
Only the GB10 row of the spec table is a measurement (`results/run_estimate_bf16.json`; `run_estimate.json` is the earlier FP8 figure, 40.57).
The other rows divide 43.05 GPU-hours by the bandwidth ratio; totals multiply by 302.

| GPU | Memory | Bandwidth | Status | Source |
|---|---|---|---|---|
| GB10 | 128 GB LPDDR5x unified | 273 GB/s | C | https://docs.nvidia.com/dgx/dgx-spark/hardware.html ; https://www.nvidia.com/en-us/products/workstations/dgx-spark/ |
| A100 80GB | 80 GB HBM2e | 2,039 GB/s (SXM; PCIe 1,935) | C | https://www.nvidia.com/en-us/data-center/a100/ |
| H100 SXM | 80 GB; HBM3 per AWS (S) | 3.35 TB/s | C | https://www.nvidia.com/en-us/data-center/h100/ ; https://aws.amazon.com/ec2/instance-types/p5/ |
| H200 SXM | 141 GB HBM3e | 4.8 TB/s ("preliminary specifications") | C | https://www.nvidia.com/en-us/data-center/h200/ |
| B200 | 180 GB HBM3e (1,440 GB / 8) | 8 TB/s (64 TB/s / 8) | D | https://www.nvidia.com/en-us/data-center/dgx-b200/ |
| GB200 | 186 GB HBM3e (372 GB / 2) | 8 TB/s (16 TB/s / 2) | D | https://www.nvidia.com/en-us/data-center/gb200-nvl72/ |
| B300 / GB300 | 278 GB (20 TB / 72), 262.5 GB (DGX B300 2.1 TB / 8), 287.5 GB (AWS 20.7 TB / 72), 268 GB (AWS 2,144 GB / 8) | up to 8 TB/s ("up to 576 TB/s" / 72) | D, S | https://www.nvidia.com/en-us/data-center/gb300-nvl72/ ; https://www.nvidia.com/en-us/data-center/dgx-b300/ ; https://aws.amazon.com/ec2/instance-types/p6/ |
| Rubin | 288 GB HBM4 | 19.2 TB/s (product page); "up to 22 TB/s" (developer blog) | C | https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/ ; https://developer.nvidia.com/blog/inside-the-nvidia-rubin-platform-six-new-chips-one-ai-supercomputer/ |
| Rubin Ultra | not published | not published | none | announced for 2027: https://blogs.nvidia.com/?p=85537 |

GB10 and the GBxxx machines:
- Shared: "The GB10 Superchip is a system-on-a-chip (SoC) based on the NVIDIA Grace Blackwell architecture";
  NVLink-C2C "CPU+GPU-coherent memory model"; DGX OS "matches the Linux distribution running on other DGX platforms"
  (https://nvidianews.nvidia.com/news/nvidia-puts-grace-blackwell-on-every-desk-and-at-every-ai-developers-fingertips ,
  https://nvidianews.nvidia.com/news/nvidia-announces-dgx-spark-and-dgx-station-personal-ai-computers , DGX Spark page).
- Different: "20-core Arm, 10 Cortex-X925 + 10 Cortex-A725" against "72 Arm Neoverse V2 cores" per Grace; one LPDDR5x pool
  against HBM3e plus separate CPU LPDDR5X. No GPU-to-GPU NVLink is listed for the GB10 (an inference from its
  specification pages, not an NVIDIA statement).

Limits: Hopper compute figures are published only with sparsity and NVIDIA publishes no dense FP16 or FP8 figure for
the GB10, so compute could not be put on one axis; bandwidth is the only figure published for every row.
