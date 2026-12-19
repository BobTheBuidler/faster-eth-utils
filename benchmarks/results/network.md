#### [faster_eth_utils.network](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/faster_eth_utils/network.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/benchmarks/test_network_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `initialize_network_objects` | 0.11326927139998588 | 0.07999296437499837 | 29.38% | 41.60% | 1.42x | ✅ |
| `name_from_chain_id` | 6.332307608252029e-06 | 6.13321211994276e-06 | 3.14% | 3.25% | 1.03x | ✅ |
| `network_from_chain_id` | 6.370779657639568e-06 | 5.986723358909018e-06 | 6.03% | 6.42% | 1.06x | ✅ |
| `short_name_from_chain_id` | 6.213766528238499e-06 | 5.76875986821737e-06 | 7.16% | 7.71% | 1.08x | ✅ |
