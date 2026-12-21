#### [faster_eth_utils.debug](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/debug.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_debug_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `get_environment_summary` | 0.1895463713333451 | 0.20328591916666028 | -7.25% | -6.76% | 0.93x | ❌ |
| `pip_freeze` | 0.19172840880000877 | 0.19076421800000767 | 0.50% | 0.51% | 1.01x | ✅ |
| `platform_info` | 1.9647202385220636e-06 | 2.0488890295021206e-06 | -4.28% | -4.11% | 0.96x | ❌ |
| `python_version` | 8.611383903236686e-07 | 1.0217794116635957e-06 | -18.65% | -15.72% | 0.84x | ❌ |
