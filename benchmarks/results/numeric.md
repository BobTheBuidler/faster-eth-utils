#### [faster_eth_utils.numeric](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/numeric.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_numeric_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `clamp[above-upper]` | 3.9371018265199614e-05 | 5.0219503793780505e-05 | -27.55% | -21.60% | 0.78x | ❌ |
| `clamp[at-lower]` | 4.0016515838075655e-05 | 4.8922160070586435e-05 | -22.25% | -18.20% | 0.82x | ❌ |
| `clamp[at-upper]` | 4.026679749692499e-05 | 4.595362861721536e-05 | -14.12% | -12.38% | 0.88x | ❌ |
| `clamp[below-lower]` | 3.505052568203486e-05 | 4.142270696692685e-05 | -18.18% | -15.38% | 0.85x | ❌ |
| `clamp[within-bounds]` | 3.967194926905455e-05 | 4.950940038293679e-05 | -24.80% | -19.87% | 0.80x | ❌ |
