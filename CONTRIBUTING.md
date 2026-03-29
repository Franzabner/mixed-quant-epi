# Contributing

Replicate with your own mixed-quant configs and hardware.

1. Generate configs using `code/surgery/mixed_quantizer.py` or create your own
2. Quantize with llama.cpp, deploy, and measure power
3. Calculate EPI using [epi-bench](https://github.com/Franzabner/epi-bench)
4. Submit to `data/community/` via PR

Especially welcome: results on non-ARM hardware (x86, GPU) to compare Pareto frontiers across architectures.
