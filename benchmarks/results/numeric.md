#### [faster_eth_utils.numeric](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/numeric.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_numeric_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `clamp[above-upper]` | 4.368278523490178e-05 | 6.145753786681003e-05 | -40.69% | -28.92% | 0.71x | ❌ |
| `clamp[at-lower]` | 4.374422781839487e-05 | 6.23213549574164e-05 | -42.47% | -29.81% | 0.70x | ❌ |
| `clamp[at-upper]` | 4.348003688089361e-05 | 6.177307036400283e-05 | -42.07% | -29.61% | 0.70x | ❌ |
| `clamp[below-lower]` | 3.8672455104378545e-05 | 5.180743178253273e-05 | -33.96% | -25.35% | 0.75x | ❌ |
| `clamp[within-bounds]` | 4.349490533193113e-05 | 6.173352799093599e-05 | -41.93% | -29.54% | 0.70x | ❌ |
