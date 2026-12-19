#### [faster_eth_utils.logging](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/faster_eth_utils/logging.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/benchmarks/test_logging_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `get_extended_debug_logger` | 0.00021414184747323495 | 0.00021077741750597276 | 1.57% | 1.60% | 1.02x | ✅ |
| `get_logger` | 3.7832945511677606e-05 | 3.487657737052763e-05 | 7.81% | 8.48% | 1.08x | ✅ |
| `setup_DEBUG2_logging` | 1.2729941681921566e-06 | 1.1500950873236543e-06 | 9.65% | 10.69% | 1.11x | ✅ |
