#### [faster_eth_utils.crypto](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/faster_eth_utils/crypto.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/BobTheBuidler-patch-6/benchmarks/test_crypto_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `keccak[bool]` | 3.079823291395493e-05 | 1.6488957103723697e-05 | 46.46% | 86.78% | 1.87x | ✅ |
| `keccak[bytes]` | 3.260568483741874e-05 | 1.6748823546383855e-05 | 48.63% | 94.67% | 1.95x | ✅ |
| `keccak[hexstr]` | 4.100348655085532e-05 | 1.8560994039725782e-05 | 54.73% | 120.91% | 2.21x | ✅ |
| `keccak[int]` | 9.343675468508084e-05 | 1.736214167900491e-05 | 81.42% | 438.16% | 5.38x | ✅ |
| `keccak[text]` | 3.5039495545782185e-05 | 1.7148819466884794e-05 | 51.06% | 104.33% | 2.04x | ✅ |
