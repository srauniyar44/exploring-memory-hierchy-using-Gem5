# gem5 Cache Experiment and Virtual Memory Report

This repository contains the scripts and report for exploring cache configurations
and virtual memory behavior using the gem5 simulator (version 23.0.0.1).

## Contents
- `hello_world.py` – Basic gem5 Standard Library script to validate setup.
- `cache_run.py` – Parameterized cache configuration script used for simulations.
- `summary_stats.txt` – Extracted cache and latency metrics from gem5 runs.
- `report.docx` – APA-style report describing the experiments, results, and analysis.

## Running Simulations
Run from your gem5 root directory:

```bash
./build/X86/gem5.opt -d out_base cache_run.py --cpu TIMING --l1i 32KiB --l1d 32KiB --l2 1MiB
./build/X86/gem5.opt -d out_l1d64 cache_run.py --l1d 64KiB
./build/X86/gem5.opt -d out_l2_2m cache_run.py --l2 2MiB
./build/X86/gem5.opt -d out_assoc_l1d16 cache_run.py --l1d_assoc 16
```

After runs, use this to summarize results:
```bash
for d in out_*; do
  echo "===== $d =====" >> summary_stats.txt
  grep -Ei "overall(hit|miss)|miss_rate|MissLatency|tlb|itb|dtb" $d/stats.txt | head -n 20 >> summary_stats.txt
  echo >> summary_stats.txt
done
```

## Author
Prepared by: [Your Name]
Date: October 2025
Course: Advanced Operating Systems (MSCS-630)
