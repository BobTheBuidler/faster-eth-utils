#### [faster_eth_utils.debug](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/faster_eth_utils/debug.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/benchmarks/test_debug_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `get_environment_summary` | 0.2304591649999793 | 0.2309357944000226 | -0.21% | -0.21% | 1.00x | ❌ |
| `pip_freeze` | 0.2289124190000166 | 0.2306497600000057 | -0.76% | -0.75% | 0.99x | ❌ |
| `platform_info` | 2.893178218445647e-06 | 3.1454673603859243e-06 | -8.72% | -8.02% | 0.92x | ❌ |
| `python_version` | 1.18642142215653e-06 | 1.2498686656516026e-06 | -5.35% | -5.08% | 0.95x | ❌ |
