#### [faster_eth_utils.network](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/faster_eth_utils/network.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/benchmarks/test_network_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `initialize_network_objects` | 0.06003411800001004 | 0.079312291999994 | -32.11% | -24.31% | 0.76x | ❌ |
| `name_from_chain_id` | 4.718036095791229e-06 | 5.617661936129176e-06 | -19.07% | -16.01% | 0.84x | ❌ |
| `network_from_chain_id` | 4.724735582838966e-06 | 5.527709276371367e-06 | -17.00% | -14.53% | 0.85x | ❌ |
| `short_name_from_chain_id` | 4.730360208234494e-06 | 5.522336117689617e-06 | -16.74% | -14.34% | 0.86x | ❌ |
