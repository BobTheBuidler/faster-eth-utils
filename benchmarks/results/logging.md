#### [faster_eth_utils.logging](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/faster_eth_utils/logging.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/benchmarks/test_logging_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `get_extended_debug_logger` | 0.00016736193944978732 | 0.0001632934383129296 | 2.43% | 2.49% | 1.02x | ✅ |
| `get_logger` | 2.919518782992931e-05 | 2.6544184707012016e-05 | 9.08% | 9.99% | 1.10x | ✅ |
| `setup_DEBUG2_logging` | 1.013266190008792e-06 | 9.059605153052193e-07 | 10.59% | 11.84% | 1.12x | ✅ |
