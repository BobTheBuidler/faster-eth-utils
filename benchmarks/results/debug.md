#### [faster_eth_utils.debug](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/debug.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_debug_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `get_environment_summary` | 0.20597950979999952 | 0.21106893739998894 | -2.47% | -2.41% | 0.98x | ❌ |
| `pip_freeze` | 0.20758174579999605 | 0.2068208650000088 | 0.37% | 0.37% | 1.00x | ✅ |
| `platform_info` | 2.344644065771851e-06 | 2.5561336557755842e-06 | -9.02% | -8.27% | 0.92x | ❌ |
| `python_version` | 1.034469285798075e-06 | 1.1535384216856793e-06 | -11.51% | -10.32% | 0.90x | ❌ |
