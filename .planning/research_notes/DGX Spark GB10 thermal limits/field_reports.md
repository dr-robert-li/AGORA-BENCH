# Field reports of thermal behaviour on DGX Spark and GB10 partner units (Oct 2025 to Dec 2026)

Research date: 2026-12-12. Almost all figures are single-owner forum reports read through page summaries; screenshots and attached logs were not readable. "acpitz" = the seven ACPI thermal zones in `/sys/class/thermal`; "GPU" = `nvidia-smi` temperature unless stated. Handles are forum pseudonyms.

Sensor caveat that applies everywhere below: `nvidia-smi` reads about 10 C (up to 17-20 C) below the hottest SoC/board sensor. Any governor keyed to `nvidia-smi` alone is looking at the wrong number.

## 1. Sustained temperatures and power under full GPU load

### Takeaway
Healthy units under sustained inference or training sit at GPU 68-82 C (`nvidia-smi`) with the hottest acpitz/CPU sensor at 85-90 C, at 60-90 W GPU power and 110-160 W for the whole box. Marginal units, or default clocks with long prefill, push the hottest acpitz zone to 93-98 C.

### Cited Findings
Reviews (measured, controlled):
- 2026-01-25, StorageReview, five units side by side (Founders, Gigabyte, Dell, Acer, ASUS; no MSI), vLLM GPT-OSS-120B, 24 stages, software sensors at 1 Hz, no external probes: peak CPU 87-88 C and GPU 80-82 C for Founders/Gigabyte/Dell (ASUS CPU "a few degrees" lower); Acer CPU 74.6 C, GPU 68 C. NVMe peak 58-63 C (Acer 51.8 C). ConnectX-7 NIC 75 C on Founders, 62 C on Acer. GPU power 69.3-76.0 W in prefill-heavy. No shutdowns. — [StorageReview](https://www.storagereview.com/review/nvidia-dgx-spark-thermal-test-how-oem-cooling-designs-stack-up)
- 2026-12-07, ServeTheHome, MSI EdgeXpert MS-C931: idle 36-46 W, sustained load 110-140 W, peak just under 160 W; ships with a 240 W Delta USB-PD adapter. No temperatures or noise figures published. — [ServeTheHome](https://www.servethehome.com/msi-edgexpert-ms-c931-review-msis-expert-take-on-gb10/5/)
- 2025-11-26, a reviewer posting on the forum about a Dell Pro Max GB10: under 80 C after a couple of hours of HPL and LLM tests; top/sides under 40 C, rear 50-55 C, under 48 dBA at 1 ft. — [NVIDIA forum 351345](https://forums.developer.nvidia.com/t/status-and-experience-on-thermal-performance/351345)

Owner reports (single units):
- 2025-11-26, DGX Spark, nanochat training for 9 h, room 18 C: GPU 77-80 C at 86-90 W, CPU about 85 C. — [NVIDIA forum 351345](https://forums.developer.nvidia.com/t/status-and-experience-on-thermal-performance/351345)
- 2025-11-24, unit not stated: acpitz temp1/temp6 92.8 C, temp2/temp4 about 84 C, temp3/temp5 74.7 C, temp7 77.8 C; temp6 approached 95 C before a shutdown. 2025-11-20, ASUS GX10: about 95 C at full load. 2025-11-14: GPU peaks in the late 80s, 24 h training runs fine. — [NVIDIA forum 348760](https://forums.developer.nvidia.com/t/dgx-spark-low-fan-speed-high-temps-device-very-hot/348760)
- 2026-01-25, DGX Spark, training: CPU 91.0 C, GPU 82.0 C, GPU 71.0 W, shutdown after about 20 min. — [NVIDIA forum 358280](https://forums.developer.nvidia.com/t/dgx-spark-shutdown-around-95-c-during-nanochat-pretraining-20-30-min/358280)
- 2026-05-27, ASUS GX10, llama.cpp long-context inference: GPU 59-75 C at 67-83 W, 2379-2392 MHz; exhaust air about 60 C (thermal image). — [NVIDIA forum 371402](https://forums.developer.nvidia.com/t/quick-test-results-regarding-dgx-spark-temperatures/371402)
- 2026-06-15, gpu_burn: 78-85 C, 0 errors. 2026-06-18, Founders unit: GPU "barely over 80c" with no extra cooling. — [NVIDIA forum 363370 p9](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=9)
- 2026-07-16/17, ASUS GX10, sustained inference at 95-96% utilisation: GPU 85-90 C at 85-93 W; acpitz zone0/zone5 96.6-96.8 C, zone2 87.7-88.6 C, other zones 76-82 C; back to about 64-66 C after stopping. — [NVIDIA forum 377044](https://forums.developer.nvidia.com/t/dgx-spark-gb10-thermal-throttling-after-ec-uefi-updates-acpi-zones-96-97c-fans-not-ramping/377044)
- 2026-10-26, Founders unit, room 25 C, EC 0x03000d07: idle TSOC 43.0 C; GPU at about 72 W for 4 min gives TSOC and TGPU 84.3 C and still rising while `nvidia-smi` shows 74 C; CPU-only load on 20 cores reached 92.0 C in 67 s with GPU at 59.8 C. Unlimited GPU load: about 2510 MHz at 84 W. — [NVIDIA forum 386805](https://forums.developer.nvidia.com/t/new-dgx-spark-fans-barely-speed-up-at-high-temps-and-cant-be-adjusted-critical-please-open-fan-control/386805)
- 2026-09/10, ASUS GX10, room 22 C: 80-82 C in prefill, under 70 C quickly after; GPU 30-33 W in decode, up to 65 W in prefill. — [NVIDIA forum 383939](https://forums.developer.nvidia.com/t/7-0-0-1019-nvidia-cpu-overheating/383939)
- 2026-09-26 (updated Oct), eight-unit pod of four DGX Spark and four MSI MS-C931: GPU power 57-102 W at default clocks, swinging up to 45 W between 250 ms samples; wall power 145-212 W per unit; hottest acpitz zone 96.1 C under a 2200 MHz lock with the whole pod loaded; readings of 93.3, 96.2 and 98.1 C seen. — [Petronella](https://petronellatech.com/blog/dgx-spark-shutdown-under-load-our-8-unit-gb10-diagnosis/)
- Sensor offset: `nvidia-smi` 74 C vs TGPU zone 84.3 C ([forum 386805](https://forums.developer.nvidia.com/t/new-dgx-spark-fans-barely-speed-up-at-high-temps-and-cant-be-adjusted-critical-please-open-fan-control/386805)); 77 C vs 96.6 C "hidden package sensor" from field diag, a 16.8 C hotspot offset ([forum 377478](https://forums.developer.nvidia.com/t/spark-abruptly-shuts-down/377478)); 77 C vs 88-90 C hwmon tj_max on an Acer ([forum 390625](https://forums.developer.nvidia.com/t/gb10-acer-veriton-gn100-hard-power-off-under-llm-inference-no-os-warning-capsule-firmware-updates-never-apply/390625)); GPU 84 C with board 95 C ([gb10-thermal-toolkit](https://github.com/maci0/gb10-thermal-toolkit)).
- CPU matters: vLLM's busy-spin pegs performance cores, so the CPU cluster sensor is often the hottest during vLLM (about 100 C reported on kernel 7.0.0-1019-nvidia, two crashes). — [NVIDIA forum 383939](https://forums.developer.nvidia.com/t/7-0-0-1019-nvidia-cpu-overheating/383939)
- 2026-06-29, one owner: llama.cpp ramps the fan loudly, while vLLM kept the fan quiet until the machine overheated and crashed. — [NVIDIA forum 371402](https://forums.developer.nvidia.com/t/quick-test-results-regarding-dgx-spark-temperatures/371402)

### Inferences
- A "normal" plateau for a healthy unit is GPU about 80 C and hottest zone 85-90 C. Sustained hottest-zone readings above about 93 C mark a marginal unit, a bad fan curve or blocked airflow.
- Prefill (long prompts, batched requests) is the hot, high-power phase (65-100 W); decode runs at 30-45 W.

### Gaps
- No external-probe or calibrated case-surface measurements found; every review used software sensors.
- No ComfyUI report gave temperatures at the moment of shutdown.
- No independent temperature figures for the MSI MS-C931 in a published review.

## 2. Where throttling starts and how it shows

### Takeaway
There is direct evidence of throttling in the high 80s: GPU clocks sag and `nvidia-smi` thermal-slowdown counters increment when GPU die is 85-90 C and the hottest acpitz zone is about 96 C. NVIDIA has published no threshold figure that I could retrieve.

### Cited Findings
- 2026-07-17, ASUS GX10: at GPU up to 90 C and zones 0/5 at 95.8-96.6 C, 68 one-second samples with the thermal-violation flag set; minimum graphics clock 2190 MHz (from 2385-2411 MHz); software slowdown counter +23.73 s, hardware +4.73 s over a run of about 4.5 min. — [NVIDIA forum 377044](https://forums.developer.nvidia.com/t/dgx-spark-gb10-thermal-throttling-after-ec-uefi-updates-acpi-zones-96-97c-fans-not-ramping/377044)
- 2026-08-05, ASUS GX10 trace before a power-off (GPU C / W / MHz / peak zone C): 89/69.1/2164/94.4; 87/74.1/2158/95.6; 87/68.4/2021/94.0; 80/67.3/2262/94.4; 87/72.4/1677/94.1 (last sample). — [NVIDIA forum 377044](https://forums.developer.nvidia.com/t/dgx-spark-gb10-thermal-throttling-after-ec-uefi-updates-acpi-zones-96-97c-fans-not-ramping/377044)
- 2026-09/10, DGX Spark units: GPU peaks 88-89 C gave `nvidia-smi` thermal margins of -6 to -7 C and 1.4-6.2% of loaded samples in thermal slowdown. At default clocks the SM clock moved between 1872 and 2431 MHz and margin between -7 and +13 C. — [Petronella](https://petronellatech.com/blog/dgx-spark-shutdown-under-load-our-8-unit-gb10-diagnosis/)
- Opinion, 2026-01-25: StorageReview suggests the tight 80-82 C GPU clustering across four chassis may be where firmware thermal management starts to intervene. — [StorageReview](https://www.storagereview.com/review/nvidia-dgx-spark-thermal-test-how-oem-cooling-designs-stack-up)
- 2025-10-31, NVIDIA staff on an 86 C reading: "well within limits for a GPU under stress". — [NVIDIA forum 349647](https://forums.developer.nvidia.com/t/dgx-spark-thermal-throttling/349647)
- 2026-05-02, ASUS GX10 owner: throttling only when CPU and GPU are both at full load. — [NVIDIA forum 368536](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536)
- 2026-08-29, Founders unit: throughput fell to 0.0 tok/s before a hard power-off. — [NVIDIA forum 377069](https://forums.developer.nvidia.com/t/nvidia-dgx-spark-gb10-thermal-throttling-fan-curve-fix-via-ec-firmware-rollback/377069)
- Separate non-thermal "stuck low power" state: clocks at about 611-617 MHz and 14-16 W at about 96% utilisation, half the tokens/s, cleared only by removing AC for 15 s to a few minutes; often follows a crash. — [NVIDIA forum 361294](https://forums.developer.nvidia.com/t/dgx-spark-performance-degradation-gpu-power-draw-issue/361294); [Petronella](https://petronellatech.com/blog/dgx-spark-shutdown-under-load-our-8-unit-gb10-diagnosis/)
- NVIDIA's user guide says throttling reduces CPU and GPU clocks and the system powers down at a shutdown limit (search snippet only; the PDF exceeded the fetch size limit). — [DGX Spark User Guide](https://docs.nvidia.com/dgx/dgx-spark/dgx-spark.pdf)

### Inferences
- The GPU throttle point (`nvidia-smi` margin 0) sits at roughly 82-83 C on the GPU die: margin of -6 to -7 at 88-89 C. That is derived from one source, not a stated specification.
- Throttling on this platform is mild (about 10% clock) and does not stop the temperature climb on marginal units, so it is not a safety net.

### Gaps
- The official throttle and shutdown temperatures in the user guide were not retrieved.
- No tokens-per-second trace through a throttle event was found in text form.

## 3. Hard shutdowns, reboots, freezes: temperatures and attribution

### Takeaway
Every abrupt power-off with a recorded temperature happened below the 104.8 C critical trip, most with the hottest zone at 93-98 C, some at 77-91 C and a few at 45-52 C. Causes are mixed and disputed: embedded-controller thermal cut-off, fast power transients at boost clocks, unified-memory exhaustion, and individual defective units.

### Cited Findings
Trip point:
- All seven acpitz zones share a 104.8 C critical trip on DGX Spark and MSI MS-C931 (2026-09). — [Petronella](https://petronellatech.com/blog/dgx-spark-shutdown-under-load-our-8-unit-gb10-diagnosis/); also cited in [NVIDIA forum 383939](https://forums.developer.nvidia.com/t/7-0-0-1019-nvidia-cpu-overheating/383939). An Acer GN100 on old firmware exposes no trip points at all. — [NVIDIA forum 390625](https://forums.developer.nvidia.com/t/gb10-acer-veriton-gn100-hard-power-off-under-llm-inference-no-os-warning-capsule-firmware-updates-never-apply/390625)

Power-offs with temperatures (all log-less, no kernel thermal message):
- 2026-01-22: CPU about 95 C, 20-30 min into training. 2026-01-25: CPU 91.0 C, GPU 82.0 C. — [NVIDIA forum 358280](https://forums.developer.nvidia.com/t/dgx-spark-shutdown-around-95-c-during-nanochat-pretraining-20-30-min/358280)
- 2026-04-18, ASUS GX10: GPU 87, 86, 85 C in the last three readings; unit had been at or above 85 C for 62 of 73 h. — [Wild Pines](https://www.wildpines.ai/blog/your-dgx-spark-is-cooking-itself/)
- 2026-04-30: acpitz 95 C then reboot; TSOC and TS1P both about 95 C. 2026-05-12: shutdown at 95 C with four concurrent sessions. 2026-08-16, room 18 C: 200k-token cold prefill reached 91 C in about 2 min, then one of two units powered off. — [NVIDIA forum 368536](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536); [page 2](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536?page=2)
- 2026-06-20, ASUS GX10: SoC 96-97 C, GPU die 87 C, GPU power peak about 95 W; the unit had survived SoC 94-96 C at 83-85 W on three earlier days. — [note.com](https://note.com/nob75note/n/ned4cc56ead79?hl=en)
- 2026-07-06: shutdown at 77-78 C before a repaste. — [NVIDIA forum 363370 p9](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=9)
- 2026-07-18, DGX Spark in field-diag PowerStress: zone0 88.7 to 97.8 C in about 9 s, power lost at 96.5 C. After EC/SoC update the unit held 97.8 C for about 50 s, did not power off, and the test returned FAIL. — [NVIDIA forum 377365](https://forums.developer.nvidia.com/t/dgx-spark-gb10-partnerdiag-powerstress-reproducibly-hard-powers-off-the-box-acpitz-88-97-8-c-in-5s-all-other-field-tests-pass/377365)
- 2026-08-01, DGX Spark: `nvidia-smi` about 77 C, hidden package sensor 96.6 C before the last shutdown. — [NVIDIA forum 377478](https://forums.developer.nvidia.com/t/spark-abruptly-shuts-down/377478)
- 2026-08-05, ASUS GX10, vLLM: zones 89-97 C then power-off, four times in about 4 h. — [NVIDIA forum 377044](https://forums.developer.nvidia.com/t/dgx-spark-gb10-thermal-throttling-after-ec-uefi-updates-acpi-zones-96-97c-fans-not-ramping/377044)
- 2026-09: last readings 93.3 C and 96.2 C before losses; another unit survived 98.1 C. Losses at 169 W and 145 W wall power while a unit survived 204-212 W for 3 min. — [Petronella](https://petronellatech.com/blog/dgx-spark-shutdown-under-load-our-8-unit-gb10-diagnosis/)
- 2026-10-07, DGX Spark: owner claims an 87 C cut-off on zone0/zone5 (GPU die 76 C). 2026-11-19, Lenovo ThinkStation PGX: six power-offs since July, each with the hottest zone at 95-98 C, yet the unit spent 18% of minutes over 30 days at 95 C or above without powering off. — [NVIDIA forum 385262](https://forums.developer.nvidia.com/t/dgx-spark-log-less-hard-power-off-under-load-thermal-sensor-fault-firmware-up-to-date-matches-rmad-case-377365/385262)
- 2026-11, Acer GN100: 95.7 C on acpitz in a 176 s request; one cut came in a request that started at 75 C. — [NVIDIA forum 390625](https://forums.developer.nvidia.com/t/gb10-acer-veriton-gn100-hard-power-off-under-llm-inference-no-os-warning-capsule-firmware-updates-never-apply/390625)

Not thermal:
- 2026-03-14, two Founders units logged at 0.1 s: the unit that shut down was not the hotter one; problems began after a February firmware and kernel update; a later power-delivery firmware fix cured one unit only. — [NVIDIA forum 363370](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370)
- 2026-08-03, ASUS GX10: failures at GPU 45-52 C with or without clock caps; fault "follows the chassis". — [NVIDIA forum 363370 p10](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=10)
- 2026-02-05, ASUS GX10, vLLM gpt-oss-120b at 131k context: GPU about 68 C at 93 W; kernel OOM and NV_ERR_NO_MEMORY, then unclean reboot. — [NVIDIA forum 358280](https://forums.developer.nvidia.com/t/dgx-spark-shutdown-around-95-c-during-nanochat-pretraining-20-30-min/358280)
- 2026-08-12/14: four power-offs with temperatures at 79 C or below and GPU capped at 2000 MHz; OOM logged 21 s before the cut; NVIDIA staff classed it as memory, not thermal. The same unit reached 90-91 C in an attended session and recovered. — [NVIDIA forum 377044](https://forums.developer.nvidia.com/t/dgx-spark-gb10-thermal-throttling-after-ec-uefi-updates-acpi-zones-96-97c-fans-not-ramping/377044)
- Memory exhaustion at about 126.5-127 GB used produces a freeze, not a clean OOM kill (2026-04/06). `vm.swappiness=0` or 1 and lower `--gpu-memory-utilization` (0.85-0.92; NVIDIA staff suggested 0.45-0.50 for one user's setup) reported to help. A mid-2026 update added an OOM killer per NVIDIA staff. — [NVIDIA forum 368536](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536); [page 2](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536?page=2); [forum 377478](https://forums.developer.nvidia.com/t/spark-abruptly-shuts-down/377478)
- 2026-07-17: vLLM engine deadlock looks like a crash: about 95% utilisation but 16-27 W and falling temperature. — [NVIDIA forum 368536 p2](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536?page=2)
- 2026-07-21, MSI EdgeXpert, 32 C room: two shutdowns; the unit stayed cool but the underside of the power brick was "extremely hot". Standing the brick on edge: no failures since. — [NVIDIA forum 377478](https://forums.developer.nvidia.com/t/spark-abruptly-shuts-down/377478)
- 2026-07-06: two of eight units shut down while idle with `nvidia-smi` at 51-54 C, chassis too hot to hold and the fan stationary. — [NVIDIA forum 363370 p9](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=9)

NVIDIA staff position:
- 2026-03-13: could not reproduce across Founders and OEM units; RMA for affected units. 2026-05-04: a 95 C shutdown is "protective rather than a random crash". 2026-06-29: thermal alone is not the cause "at this stage". 2026-08-05: not reproducible on a Founders unit; OEM owners go to their vendor. 2026-08-07: shutdown reports under investigation. A failed or uncompleted Field Diagnostic qualifies for RMA. — [forum 363370](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370); [forum 368536 p2](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536?page=2); [forum 377044](https://forums.developer.nvidia.com/t/dgx-spark-gb10-thermal-throttling-after-ec-uefi-updates-acpi-zones-96-97c-fans-not-ramping/377044); [forum 377478](https://forums.developer.nvidia.com/t/spark-abruptly-shuts-down/377478); [forum 377069](https://forums.developer.nvidia.com/t/nvidia-dgx-spark-gb10-thermal-throttling-fan-curve-fix-via-ec-firmware-rollback/377069)
- Field-diag failure codes seen: PowerStress MODS-020000600139 ("temperature limits exceeded or the thermal sensor is broken or miscalibrated"); ThermalStress MODS-020000281445 (thermal resistance too high; one unit measured 0.484 C/W filtered, 0.562 C/W max). — [forum 377478](https://forums.developer.nvidia.com/t/spark-abruptly-shuts-down/377478); [forum 385262](https://forums.developer.nvidia.com/t/dgx-spark-log-less-hard-power-off-under-load-thermal-sensor-fault-firmware-up-to-date-matches-rmad-case-377365/385262)

### Inferences
- The OS-visible 104.8 C trip is not the operative limit. A hardware or EC cut-off acts on something the OS does not see cleanly, and in practice fires when the hottest acpitz zone reads 93-98 C. The cut-off is not a fixed threshold on that reading: the same units survive 95-98 C at other times.
- The risk is in transients. Zones can rise about 9 C in 9 s at the start of a long prefill, so a governor polling every 30-60 s with a limit near 90 C can be overtaken.
- Abrupt power-offs leave no logs. A power-off with low temperatures points to memory exhaustion or power delivery, not heat.

### Gaps
- The actual EC cut-off sensor and temperature are not documented anywhere I found; owners asked NVIDIA directly (2026-11-30) and got no answer.
- No shutdown temperature report from an MSI MS-C931 owner with sensor data, other than the eight-unit pod post, which does not say which brand each lost unit was.

## 4. Firmware, BIOS and OS changes

### Takeaway
Firmware changed fan and power behaviour several times in 2026 and the changes cut both ways: some owners got cooler units, others report quieter fans and hotter running after EC 0x03000xxx, and the latest Founders EC (0x03000d07) blocks third-party fan control. No release has ended the reports.

### Cited Findings
- EC version sequence seen on Founders units: 0x02004e18 to 0x03000302 (applied 2026-04-29 on one unit, with SoC 0x0200941a to 0x0200980f) to 0x03000508 (mid-2026, SoC 0x02009b0b, USB-C PD 0x00000516) to 0x03000d07 (by 2026-10, with DGX OS 7.6.0, BIOS 5.36_0ACUM028, SoC 0x02009e0f, PD 0x00000519). — [forum 368536 p2](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536?page=2); [forum 377365](https://forums.developer.nvidia.com/t/dgx-spark-gb10-partnerdiag-powerstress-reproducibly-hard-powers-off-the-box-acpitz-88-97-8-c-in-5s-all-other-field-tests-pass/377365); [forum 386805](https://forums.developer.nvidia.com/t/new-dgx-spark-fans-barely-speed-up-at-high-temps-and-cant-be-adjusted-critical-please-open-fan-control/386805)
- ASUS GX10 uses different numbering: EC 0x02000004/5/6, UEFI 0x03000005/6/7. Static analysis of the ASUS EC fan curve (not measured): 48% at 85 C, 54% at 93 C, 68% at 95 C, 100% at 97 C; unchanged between 0x02000005 and 0x02000006. — [forum 377044](https://forums.developer.nvidia.com/t/dgx-spark-gb10-thermal-throttling-after-ec-uefi-updates-acpi-zones-96-97c-fans-not-ramping/377044)
- Founders EC 0x03000d07, measured 2026-10-26: fans about 2030 rpm at idle and up to 80 C, about 2520 rpm above 80 C, about 3080-3160 rpm above 90 C; controller maximum 4350 rpm never reached. Two curves exist, chosen at boot: curve 1 ramps from about 40 C to full by 85 C; curve 2 holds idle speed to 80 C and reaches full speed only above 101 C. — [forum 386805](https://forums.developer.nvidia.com/t/new-dgx-spark-fans-barely-speed-up-at-high-temps-and-cant-be-adjusted-critical-please-open-fan-control/386805)
- EC rollback 0x03000508 to 0x02004e18 (`fwupdmgr downgrade`): one owner of a Gigabyte and an MSI unit (2026-07-16) reports idle 60 C to 32 C and no more PROCHOT trips; one Founders owner confirms (2026-08-15); two Founders owners report no effect (2026-08-15, 2026-09-02: PowerStress failed at 97.1 C before and 97.4 C after). The first owner's claim of 35-37 C under 120-125 W load is implausible and was written by an AI agent. — [forum 377069](https://forums.developer.nvidia.com/t/nvidia-dgx-spark-gb10-thermal-throttling-fan-curve-fix-via-ec-firmware-rollback/377069)
- EC 0x03000d07 added a permission check on the EC command that the fan-override modules used, so they stop working on it (analysis 2026-10-27, inferred). The override is reported to still work on current MSI firmware (2026-10-27, one owner, no version). Fan rpm became readable via `lm-sensors` on recent firmware. — [forum 386805](https://forums.developer.nvidia.com/t/new-dgx-spark-fans-barely-speed-up-at-high-temps-and-cant-be-adjusted-critical-please-open-fan-control/386805)
- February 2026 firmware and kernel update: one owner dates the onset of shutdowns on two Founders units to it; a later power-delivery firmware fixed one. A March 2026 "latest firmware" reportedly addressed the stuck low-power state. USB-C PD 0x500 to 0x507 did not cure one ASUS unit. — [forum 363370](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370); [forum 361294](https://forums.developer.nvidia.com/t/dgx-spark-performance-degradation-gpu-power-draw-issue/361294); [forum 363370 p10](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=10)
- ASUS firmware v0103 (March 2026) "reportedly" lowers temperatures 8-10 C (blog claim, not measured by the author). — [Wild Pines](https://www.wildpines.ai/blog/your-dgx-spark-is-cooking-itself/)
- Kernel 7.0.0-1019-nvidia (2026-09-21): CPU about 100 C during vLLM inference and two crashes after upgrading; other posters blame vLLM's spin-wait, not the kernel. No fixed kernel identified. — [forum 383939](https://forums.developer.nvidia.com/t/7-0-0-1019-nvidia-cpu-overheating/383939)
- Partner firmware trails Founders firmware by several versions (community statement, 2026-07-16); NVIDIA staff say OEMs own firmware delivery (2026-12-03). MSI BIOS 1.8.0 has no fan settings; all eight pod units were on latest LVFS firmware on 2026-09-30. — [forum 377044](https://forums.developer.nvidia.com/t/dgx-spark-gb10-thermal-throttling-after-ec-uefi-updates-acpi-zones-96-97c-fans-not-ramping/377044); [forum 390625](https://forums.developer.nvidia.com/t/gb10-acer-veriton-gn100-hard-power-off-under-llm-inference-no-os-warning-capsule-firmware-updates-never-apply/390625); [Petronella](https://petronellatech.com/blog/dgx-spark-shutdown-under-load-our-8-unit-gb10-diagnosis/)
- 2026-07-25: latest firmware gave a consistent drop of about 2% in performance (one owner). 2026-10-26: idle fan power about 10 W against about 5 W before recent EC updates (one owner). — [forum 363370 p10](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=10); [forum 386805](https://forums.developer.nvidia.com/t/new-dgx-spark-fans-barely-speed-up-at-high-temps-and-cant-be-adjusted-critical-please-open-fan-control/386805)

### Inferences
- On current Founders firmware the fan can sit below 75% of maximum rpm at 90 C. A software governor cannot count on the fan curve to hold temperature.
- Firmware state should be recorded with any thermal measurement (`fwupdmgr get-devices`), because results do not transfer across EC versions.

### Gaps
- No NVIDIA release note describing a fan-curve or throttle-threshold change was found.
- MSI's EC and BIOS version history and its fan curve are undocumented in the sources read.

## 5. Founders unit against partner units (reader has an MSI MS-C931)

### Takeaway
Evidence on MSI is thin and contradictory: MSI and one video reviewer say it runs cooler, while the only multi-unit owner measurement found has four MSI units 6-8 C hotter than four Founders units at equal clock and power. Acer is the one chassis with a clear measured advantage.

### Cited Findings
- 2026-09/10, four MSI MS-C931 and four DGX Spark in one pod: at the same GPU clock and power the MSI units ran 6-8 C hotter; cause not found; MSI BIOS 1.8.0 has no fan settings. In the same post, after a rack move, start-of-prefill temperatures on the Sparks rose from 70-72 C to 78-83 C by the sixth cycle while MSI units stayed at about 70-76 C (author suspects shared shelf air). — [Petronella](https://petronellatech.com/blog/dgx-spark-shutdown-under-load-our-8-unit-gb10-diagnosis/)
- MSI vendor claim (search snippet; page returned 403): SoC 85 C on EdgeXpert against 86 C on the Founders unit in NVIDIA's GPU stress test, lower SSD, top and rear-panel temperatures, surface below 51 C, over 200 W sustained without throttling; vapor chamber, heat pipes, copper fins. — [MSI blog](https://www.msi.com/blog/unlocking-potential-why-is-msi-edgexperts-ai-performance-faster-despite-using-the-same-grace-blackwell-architecture)
- 2025-11-26/28, forum poster citing a Level1Techs video: MSI has better thermal and power dissipation and is 5-10% faster on most tasks (no figures in the post). — [NVIDIA forum 352695](https://forums.developer.nvidia.com/t/msi-edgexpert-vs-dgx-spark/352695)
- Blog claim that the MSI runs 10-15 C cooler than the ASUS GX10 (unsourced). — [Wild Pines](https://www.wildpines.ai/blog/your-dgx-spark-is-cooking-itself/)
- 2026-03-04: three MSI EdgeXperts unaffected by the stuck low-power state that hit the same owner's Founders unit. — [NVIDIA forum 361294](https://forums.developer.nvidia.com/t/dgx-spark-performance-degradation-gpu-power-draw-issue/361294)
- MSI's chassis leaves room for a 120 mm fan under the unit (2026-05-02 forum comment). — [NVIDIA forum 368536](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536)
- 2026-12-07, ServeTheHome on the MS-C931: SSD cooled by a heatsink on the bottom cover; all GB10 systems perform almost identically; MSI measurably but slightly faster than the ASUS. — [ServeTheHome](https://www.servethehome.com/msi-edgexpert-ms-c931-review-msis-expert-take-on-gb10/)
- 2026-01-25, StorageReview: Acer 10-14 C cooler on CPU and 12-14 C on GPU than Founders, Gigabyte, Dell and ASUS. Dell had one of the highest burst CPU peaks but competitive sustained temperatures. — [StorageReview](https://www.storagereview.com/review/nvidia-dgx-spark-thermal-test-how-oem-cooling-designs-stack-up)
- Shutdown reports exist for every brand: Founders, ASUS, HP, Lenovo, Acer, Gigabyte and MSI. One Lenovo owner reported no overheating restarts (2026-04-30); another Lenovo unit had six power-offs (2026-11-19). — [forum 363370](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370); [forum 368536](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536); [forum 385262](https://forums.developer.nvidia.com/t/dgx-spark-log-less-hard-power-off-under-load-thermal-sensor-fault-firmware-up-to-date-matches-rmad-case-377365/385262)
- Power adapters: 240 W for Founders, MSI, HP and ASUS; 280 W for Dell (owner statement, 2026-03-14). — [forum 363370](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370); [ServeTheHome](https://www.servethehome.com/msi-edgexpert-ms-c931-review-msis-expert-take-on-gb10/5/)

### Inferences
- Unit-to-unit variance inside one brand (6-8 C between two Founders units; 10-15 C between two ASUS units) is as large as any claimed brand difference. The reader should characterise their own unit, not rely on MSI's reputation.

### Gaps
- No independent published temperature measurement of the MS-C931. The Level1Techs video itself was not viewed.
- No data on Gigabyte AI TOP Atom or HP ZGX Nano beyond inclusion in group tests or passing mentions.

## 6. Mitigations and measured effect

### Takeaway
A GPU clock cap of 2000-2300 MHz with `nvidia-smi -lgc` is the standard fix: 14-22 C lower peaks, GPU power down from about 75-85 W to 43-51 W, and 0-5% loss on LLM work. It ends most but not all power-offs; vLLM users also need a CPU frequency cap.

### Cited Findings
Clock caps:
- 2026-06-14: 2456 to 1982 MHz gave GPU peak 82 to 68 C, CPU peak 93 to 78 C, power 74 to 43 W; 12 h quantisation job 0.6% slower. — [NVIDIA forum 372662](https://forums.developer.nvidia.com/t/cooler-gb10-temps-almost-no-performance-lost/372662)
- 2026-06-15, ASUS GX10 at 2000 MHz: peak about 84 to about 62 C; image generation 12.5% slower, LLM decode about 2% slower. 2026-06-09: 43 W to 25 W at about 113 tok/s unchanged; prefill about 80 W to 60 W or less. Image generation 3% slower at 2200 MHz. — [NVIDIA forum 372662](https://forums.developer.nvidia.com/t/cooler-gb10-temps-almost-no-performance-lost/372662)
- 2026-10-25/26, Founders: `-lgc 300,2200` gives about 2190 MHz at 51 W against about 2510 MHz at 84 W; temperature from above 95 C to 76-81 C. — [NVIDIA forum 386805](https://forums.developer.nvidia.com/t/new-dgx-spark-fans-barely-speed-up-at-high-temps-and-cant-be-adjusted-critical-please-open-fan-control/386805)
- 2026-04-18, ASUS GX10 at 2200 MHz: 78-88 C to 65-69 C, no shutdowns since. — [Wild Pines](https://www.wildpines.ai/blog/your-dgx-spark-is-cooking-itself/)
- 2026-05-01, `--lock-gpu-clocks 0,2150` on Qwen3.5-122B with vLLM: 28.75 vs 30.77 t/s single request, 68.81 vs 72.99 t/s at four, 185.35 vs 186.76 t/s at sixteen (2-7% cost). — [NVIDIA forum 368536](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536)
- 2026-09/10, eight-unit pod: power-offs 2 in 22 long-prefill starts at default clocks; 0 in 66 at 2200 MHz; 0 in 448 at 2300 MHz including a 62 min soak; 0 in 224 at 2400 MHz. Cost at 2200 MHz: 2-3% single-user decode, none at 32 users. 2300 vs 2200 MHz: 1.3-1.4% more decode, 2.6-3.2% more prefill, 2-5% more wall power. The cap lowers peak power (83.9 W at 2200 MHz) but the hottest zone still reached 96.1 C under full pod load. — [Petronella](https://petronellatech.com/blog/dgx-spark-shutdown-under-load-our-8-unit-gb10-diagnosis/)
- Caps that were not enough: `-lgc 0,2000` alone did not stop a cold 200k-token prefill shutdown; `-lgc 200,1800` plus CPU max 2.0 GHz plus external cooling did (2026-08-16). Failures at 45-52 C continued under 2.2 GHz GPU and 2.7 GHz CPU caps (2026-08-03). A 2500 MHz cap did not save one Founders unit (2026-03-14). — [forum 368536 p2](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536?page=2); [forum 363370 p10](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=10); [forum 363370](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370)
- The cap resets at reboot; owners apply it from a systemd oneshot unit. `nvidia-smi -pl` power limits are reported not to work on this chip. — [forum 372662](https://forums.developer.nvidia.com/t/cooler-gb10-temps-almost-no-performance-lost/372662); [forum 363370 p10](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=10)

CPU caps (vLLM):
- 2026-09/10: performance cores capped at 2600 MHz gave zone0 decode plateau 57.4 C against 80.5 C at 3600 MHz, no measured throughput loss. 2.3 GHz cap with schedutil: overheating resolved, no drop in inference speed. — [forum 383939](https://forums.developer.nvidia.com/t/7-0-0-1019-nvidia-cpu-overheating/383939); [forum 386805](https://forums.developer.nvidia.com/t/new-dgx-spark-fans-barely-speed-up-at-high-temps-and-cant-be-adjusted-critical-please-open-fan-control/386805)

Fans, airflow, placement:
- Third-party fan control (dgx-spark-fan-control) at full speed: no crashes over about 24 h of constant load; CPU and GPU 50-70 C under load (2026-09-26). Works on EC 0x03000508, blocked on 0x03000d07. — [forum 383939](https://forums.developer.nvidia.com/t/7-0-0-1019-nvidia-cpu-overheating/383939); [forum 385388](https://forums.developer.nvidia.com/t/hard-thermal-shutdown-during-prefill-on-long-context-using-latest-spark-vllm-docker/385388); [forum 386805](https://forums.developer.nvidia.com/t/new-dgx-spark-fans-barely-speed-up-at-high-temps-and-cant-be-adjusted-critical-please-open-fan-control/386805)
- 140 mm fan under an ASUS unit: GPU steady at 55-60 C in single-stream 122B inference (2026-07-13). External temperature-controlled fans: about 72 C at full training load (2026-01-01). Air-conditioner airflow: CPU about 5 C lower, full clocks without shutdown (2026-06). Room next to an open window at about 0 C outside: training ran 4+ h where it had died in 20 min (2026-01-25). — [forum 363370 p10](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=10); [forum 351345](https://forums.developer.nvidia.com/t/status-and-experience-on-thermal-performance/351345); [forum 372662](https://forums.developer.nvidia.com/t/cooler-gb10-temps-almost-no-performance-lost/372662); [forum 358280](https://forums.developer.nvidia.com/t/dgx-spark-shutdown-around-95-c-during-nanochat-pretraining-20-30-min/358280)
- Board temperature at 2000 MHz: 94-96 C with a reversed fan, 77 C with the fan corrected, 74-77 C in open air. — [gb10-thermal-toolkit](https://github.com/maci0/gb10-thermal-toolkit)
- Raising the unit a few inches, standing it on its side, cleaning the front grille, 40 cm rear clearance, removing the outer shell (two GX10s for six weeks without crashes): all reported as helpful, none with temperature figures. A big front fan alone was reported insufficient. Thermoelectric coolers: over 4,000 USD rack with minimal impact, and condensation. — [forum 368536](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536); [forum 363370 p9](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=9); [forum 351345](https://forums.developer.nvidia.com/t/status-and-experience-on-thermal-performance/351345)
- Separating stacked power bricks cut power-offs from 2 in 22 to 1 in 233 long-prefill starts at default clocks. — [Petronella](https://petronellatech.com/blog/dgx-spark-shutdown-under-load-our-8-unit-gb10-diagnosis/)

Repaste:
- 2026-07-06: hardened factory paste replaced and 1.5 mm memory pads swapped; unit that shut down at 77-78 C now runs at 84-85 C without shutting down. 2026-05-04: factory paste found cracked on two units. Voids warranty. — [forum 363370 p9](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=9); [forum 368536 p2](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536?page=2)

Software governors and pausing:
- An open-source governor reads the hottest acpitz zone every 3 s and moves the clock cap in 150 MHz steps between 1500 and 3003 MHz: step down at 91 C, step up at 87 C, drop to the floor at 94 C. Its author describes 94-96 C as "one step from the cutoff". — [gb10-thermal-toolkit](https://github.com/maci0/gb10-thermal-toolkit)
- 2026-01-22: pausing training when CPU reached 91 C did not prevent shutdowns on one (later RMA'd) unit. — [forum 358280](https://forums.developer.nvidia.com/t/dgx-spark-shutdown-around-95-c-during-nanochat-pretraining-20-30-min/358280)
- 2026-08-01: a 2000 MHz "thermal guard" held the hidden hotspot to 82.7 C over a 10 min load, 16/16 requests. — [forum 377478](https://forums.developer.nvidia.com/t/spark-abruptly-shuts-down/377478)
- A watchdog keyed to `nvidia-smi` temperature alone never fired before power-offs (2026-11-30). — [forum 390625](https://forums.developer.nvidia.com/t/gb10-acer-veriton-gn100-hard-power-off-under-llm-inference-no-os-warning-capsule-firmware-updates-never-apply/390625)

### Inferences
- For a pause/resume governor: the published community design acts at 91 C and panics at 94 C on the hottest acpitz zone, and power-offs cluster from 93 C upward on that sensor. A pause limit of 85 C on the hottest acpitz zone leaves about 8 C to the lowest commonly reported cut-off reading; the same limit applied to `nvidia-smi` would correspond to about 95 C or more on the hottest zone and leaves none.
- Pausing a container removes load in seconds, but the pre-shutdown rise can be 9 C in 9 s, so the governor should poll every few seconds and read all acpitz zones, taking the maximum.
- Combining a static clock cap (2200-2300 MHz) with the pause governor addresses both mechanisms seen in the reports: heat and power transients at boost clocks.

### Gaps
- No measured comparison of duty cycling against clock capping at equal throughput.
- No measurement of laying the unit on its side.

## 7. Long-term damage, RMA patterns, SSD and memory temperatures

### Takeaway
No report ties sustained high temperature to component failure or measured performance decay. What exists is degraded thermal paste on some units, RMAs granted on field-diagnostic failures, and NVMe temperatures of 50-63 C under load.

### Cited Findings
- NVMe: peak 58-63 C in sustained vLLM tests on Founders, Gigabyte, Dell and ASUS, 51.8 C on Acer; the slow rise independent of workload spikes points to heat soak from neighbours (2026-01-25). Idle 39.9 C (2025-10-23); 49.9 C at light load (2026-05-04). — [StorageReview](https://www.storagereview.com/review/nvidia-dgx-spark-thermal-test-how-oem-cooling-designs-stack-up); [forum 348760](https://forums.developer.nvidia.com/t/dgx-spark-low-fan-speed-high-temps-device-very-hot/348760); [forum 368536 p2](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536?page=2)
- Paste: factory paste cracked on two units (2026-05-04) and hardened on another (2026-07-06). One ASUS unit ran 10-15 C hotter than its twin after a vendor repair in March 2026. — [forum 368536 p2](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536?page=2); [forum 363370 p9](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370?page=9); [Wild Pines](https://www.wildpines.ai/blog/your-dgx-spark-is-cooking-itself/)
- RMA: a replacement offered 2026-01-24; RMA approved 2026-07-23 after PowerStress failure; another approved 2026-08-07; a Founders unit entered RMA 2026-10-13 after dying mid-diagnostic; one in progress 2026-08-16. On 2026-03-13 NVIDIA said no RMA units with this symptom had yet been received. — [forum 358280](https://forums.developer.nvidia.com/t/dgx-spark-shutdown-around-95-c-during-nanochat-pretraining-20-30-min/358280); [forum 377365](https://forums.developer.nvidia.com/t/dgx-spark-gb10-partnerdiag-powerstress-reproducibly-hard-powers-off-the-box-acpitz-88-97-8-c-in-5s-all-other-field-tests-pass/377365); [forum 377478](https://forums.developer.nvidia.com/t/spark-abruptly-shuts-down/377478); [forum 385388](https://forums.developer.nvidia.com/t/hard-thermal-shutdown-during-prefill-on-long-context-using-latest-spark-vllm-docker/385388); [forum 363370](https://forums.developer.nvidia.com/t/dgxspark-temperature-too-high-automatic-shutdown/363370)
- Long hot running without failure: an ASUS unit at or above 85 C GPU for 62 of 73 h; a Lenovo unit at 95 C or above on the hottest zone for 18% of minutes over 30 days. Both also suffered power-offs. — [Wild Pines](https://www.wildpines.ai/blog/your-dgx-spark-is-cooking-itself/); [forum 385262](https://forums.developer.nvidia.com/t/dgx-spark-log-less-hard-power-off-under-load-thermal-sensor-fault-firmware-up-to-date-matches-rmad-case-377365/385262)
- Positive long runs: nanochat training for 9+ days without heat trouble (2025-11-13 report). — [forum 351345](https://forums.developer.nvidia.com/t/status-and-experience-on-thermal-performance/351345)
- Memory bandwidth fell from about 262 to about 239 GB/s over uptime and was restored by a reboot (4-5% decode); the author treats this as a software state, not damage. — [Petronella](https://petronellatech.com/blog/dgx-spark-shutdown-under-load-our-8-unit-gb10-diagnosis/)
- Concern, not a finding: abrupt power-offs risk filesystem corruption (2025-11-17 forum comment). — [forum 351345](https://forums.developer.nvidia.com/t/status-and-experience-on-thermal-performance/351345)

### Inferences
- The practical cost of running hot is lost work from power-offs, not documented hardware death. Thermal paste ageing is a plausible slow degradation path: a unit whose temperatures creep up over months at the same load is the pattern to watch.
- The SSD stays well under typical NVMe limits even when the SoC is at its ceiling.

### Gaps
- No LPDDR5X temperature measurement exists in any source; the platform exposes no memory sensor that owners identified.
- No SSD failure or wear report tied to heat; no failure-rate statistics by brand.
- The platform is 14 months old; long-term reliability data does not exist yet.

## 8. Teardowns and thermal design

### Takeaway
One Founders teardown documents two 12 V fans, a heat spreader or vapor chamber over the GB10, thermal pads coupling all eight LPDDR5X packages to the same heatsink, the SSD on the back of the board against the bottom cover, and two TI remote temperature sensors.

### Cited Findings
- 2026-04-30, Founders 4 TB teardown: two Delta NS8CC50 fans (12 V, 0.5 A each); heat dissipation module on an aluminium base plate; summary says a vapor chamber covers the GB10 while the body text describes a heat spreader; heat pipes for the network controller and DrMOS stages; thermal pads on memory, buck inductors and MOSFETs. Eight SK Hynix 16 GB LPDDR5X packages, four each side of the GB10, padded to the heatsink. Samsung PM9E1 2242 SSD on the back of the board with a graphite pad to the rear cover. Sensors: TI TMP461 (left) and TMP451 (right), SMBus. Adapter: Delta ADP-240LB B, 48 V 5 A, PD 3.1; Infineon CYPD8229 PD controller. GB10 thermal design power 140 W. — [ChargerLAB](https://www.chargerlab.com/teardown-of-nvidia-dgx-spark-4tb/)
- ASUS GX10: copper base plate over nearly every major chip, heat pipes to the heatsink, two fans. — [ServeTheHome](https://www.servethehome.com/asus-ascent-gx10-review-a-new-nvidia-gb10-solution/2/)
- MSI MS-C931: SSD heatsink on the bottom cover; MSI describes vapor chamber, heat pipes and copper fins (vendor statement). — [ServeTheHome](https://www.servethehome.com/msi-edgexpert-ms-c931-review-msis-expert-take-on-gb10/); [MSI blog](https://www.msi.com/blog/unlocking-potential-why-is-msi-edgexperts-ai-performance-faster-despite-using-the-same-grace-blackwell-architecture)
- Sensor names seen on Founders firmware: TSOC (whole chip, usually hottest), TGPU, TS0P/TS1P (performance-core clusters), TS0E/TS1E (efficiency cores), TUNC. On older firmware zone0 and zone5 report identical values. hwmon exposes `tj_max` and `cpu_p_clu0` on some firmware. — [forum 386805](https://forums.developer.nvidia.com/t/new-dgx-spark-fans-barely-speed-up-at-high-temps-and-cant-be-adjusted-critical-please-open-fan-control/386805); [forum 368536](https://forums.developer.nvidia.com/t/dgx-spark-stability-out-of-ram-overheating/368536); [forum 377365](https://forums.developer.nvidia.com/t/dgx-spark-gb10-partnerdiag-powerstress-reproducibly-hard-powers-off-the-box-acpitz-88-97-8-c-in-5s-all-other-field-tests-pass/377365); [forum 390625](https://forums.developer.nvidia.com/t/gb10-acer-veriton-gn100-hard-power-off-under-llm-inference-no-os-warning-capsule-firmware-updates-never-apply/390625)
- Opinion (reviewer, 2025-11-26): the Founders front panel restricts airflow compared with the Dell. — [forum 351345](https://forums.developer.nvidia.com/t/status-and-experience-on-thermal-performance/351345)

### Inferences
- Memory shares the SoC heatsink, so memory temperature follows heatsink temperature; with the hottest zone at 95 C the memory packages are likely well above their idle temperature, but nobody has measured it.
- The acpitz zones are SoC-internal sensors exposed through the EC; the EC cut-off may also use the board-level TMP451/TMP461 sensors, which the OS does not expose. This would explain power-offs that do not line up with any OS-visible reading.

### Gaps
- No MSI MS-C931 teardown with fan model or sensor placement was found.
- The mapping of acpitz zone numbers to physical sensors is not documented and differs by firmware.

## Source reliability notes

- Forum figures are self-reported from single units, many pasted from AI-generated analyses; treat each as one data point.
- The Wild Pines post contains hardware errors (it states "192GB HBM3e" and a 3003 MHz "default clock"); its logged temperatures are usable, its claims about other brands and firmware are not verified.
- The Petronella post is the most careful multi-unit measurement found and the only one covering the MS-C931, but it is a vendor blog and names no firmware versions per unit.
- A search summary attributed the "77 C vs 96.6 C hidden sensor" reading to an MSI unit; on reading the thread it came from a DGX Spark owner. The MSI owner in that thread reported a hot power brick, with no temperatures.
- Not retrieved: NVIDIA user guide PDF (too large), both MSI blog posts (HTTP 403), reddit threads, Level1Techs and other video content, GitHub issues on llama.cpp or vLLM.
