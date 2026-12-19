#### [faster_eth_utils.crypto](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/crypto.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_crypto_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `keccak[bool]` | 2.6638531544441422e-05 | 1.4303810802645994e-05 | 46.30% | 86.23% | 1.86x | ✅ |
| `keccak[bytes]` | 2.890285913848231e-05 | 1.4333316634165722e-05 | 50.41% | 101.65% | 2.02x | ✅ |
| `keccak[hexstr]` | 3.518742521096565e-05 | 1.6082788793424054e-05 | 54.29% | 118.79% | 2.19x | ✅ |
| `keccak[int]` | 7.927031730452017e-05 | 1.4759445962516717e-05 | 81.38% | 437.08% | 5.37x | ✅ |
| `keccak[text]` | 3.0038877048721327e-05 | 1.4797190034961745e-05 | 50.74% | 103.00% | 2.03x | ✅ |
