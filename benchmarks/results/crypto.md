#### [faster_eth_utils.crypto](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/faster_eth_utils/crypto.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/benchmarks/test_crypto_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `keccak[bool]` | 2.7420861267600155e-05 | 1.4546820910503771e-05 | 46.95% | 88.50% | 1.89x | ✅ |
| `keccak[bytes]` | 2.9181008276021548e-05 | 1.459832293580975e-05 | 49.97% | 99.89% | 2.00x | ✅ |
| `keccak[hexstr]` | 3.600334900189513e-05 | 1.6542076573497477e-05 | 54.05% | 117.65% | 2.18x | ✅ |
| `keccak[int]` | 8.084457189976278e-05 | 1.508303715915749e-05 | 81.34% | 436.00% | 5.36x | ✅ |
| `keccak[text]` | 3.0805534565430665e-05 | 1.5019193361656213e-05 | 51.25% | 105.11% | 2.05x | ✅ |
