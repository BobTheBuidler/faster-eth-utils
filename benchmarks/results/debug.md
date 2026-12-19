#### [faster_eth_utils.debug](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/faster_eth_utils/debug.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/benchmarks/test_debug_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `get_environment_summary` | 0.2249997520000079 | 0.2207525462000149 | 1.89% | 1.92% | 1.02x | ✅ |
| `pip_freeze` | 0.22983687260000352 | 0.2246719930000154 | 2.25% | 2.30% | 1.02x | ✅ |
| `platform_info` | 2.3850647061314755e-06 | 2.635314237074305e-06 | -10.49% | -9.50% | 0.91x | ❌ |
| `python_version` | 9.64882636024349e-07 | 1.1076539048974552e-06 | -14.80% | -12.89% | 0.87x | ❌ |
