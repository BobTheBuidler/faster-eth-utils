#### [faster_eth_utils.numeric](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/faster_eth_utils/numeric.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/benchmarks/test_numeric_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `clamp[above-upper]` | 5.8087496721548883e-05 | 6.0536052395988194e-05 | -4.22% | -4.04% | 0.96x | ❌ |
| `clamp[at-lower]` | 5.390544626058482e-05 | 6.039094371811951e-05 | -12.03% | -10.74% | 0.89x | ❌ |
| `clamp[at-upper]` | 5.390043210979911e-05 | 5.981604881816561e-05 | -10.98% | -9.89% | 0.90x | ❌ |
| `clamp[below-lower]` | 5.305853922975554e-05 | 5.19983658095112e-05 | 2.00% | 2.04% | 1.02x | ✅ |
| `clamp[within-bounds]` | 5.404798008410599e-05 | 6.101886908881716e-05 | -12.90% | -11.42% | 0.89x | ❌ |
