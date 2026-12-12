# Local measurements on the reader's machine (2026-12-10 to 2026-12-12)

Measured by the session on the machine itself, not from the web. Machine: MSI MS-C931 (GB10), BIOS 5.36_1.8.0,
kernel 7.0.0-1025-nvidia, 128 GB unified memory. Sensor used throughout: the hottest of seven ACPI thermal zones
(`/sys/class/thermal/thermal_zone*/temp`, type `acpitz`), sampled once a second.

- Each ACPI zone exposes one trip point only: `critical` at 104.8 C. No passive or hot trip is exposed. Policy `step_wise`.
- `nvidia-smi` on GB10 reports "GPU Current Temp" about 3-4 C below the hottest ACPI zone at idle (55 C against 59 C),
  "GPU T.Limit Temp 40 C", and N/A for the shutdown and slowdown limits. Throttle-reason bits read 0 at idle.
- A GPU clock cap of 2200 MHz (`sudo nvidia-smi -lgc 300,2200`) has been in force since 2026-12-10; reported clock 2184 MHz.
- Idle: about 10 W GPU power, 52-56 C.
- vLLM serving a 8-9B model at FP8, concurrency 64 to 500, for an hour or more: about 25 W GPU power, steady 81-84 C.
- 2026-12-10, before the clock cap: a concurrency-64 run reached 95.5 C (up to 81 W GPU power recorded in that period).
- llama.cpp, 30B dense model at Q4_K_M, generation: about 30-31 W, rising slowly from 73 C to about 85 C over three to four minutes.
- llama.cpp, same model, reading a 48,000-token prompt (about 1,020 tokens/s): about 68-72 W. From a 56 C start the
  hottest zone reached 95 C in about 22 s (roughly 1.5-2 C per second at first, slower near the top). Twice a watchdog
  killed the job at 95.0-95.1 C; the host was unharmed.
- With a governor that freezes the container (docker pause) at 85 C and resumes at 56 C: peak after the freeze 86.0-86.7 C
  (overshoot under 2 C); cooling from 85 C to 56 C takes roughly 30-60 s; during prompt reading the machine does
  about 15-18 s of work per cycle; during generation it runs three to four minutes between pauses.
- 2026-12-09: a run exhausted unified memory and took the host down (a memory event, not a thermal one).
- No thermal shutdown by the hardware has been observed; the highest temperature ever recorded is 95.5 C.
