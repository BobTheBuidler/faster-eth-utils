#### [faster_eth_utils.crypto](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/crypto.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_crypto_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `keccak[bool]` | 2.4576944543602614e-05 | 1.2806699282196495e-05 | 47.89% | 91.91% | 1.92x | ✅ |
| `keccak[bytes]` | 2.6129062732512693e-05 | 1.3030552122147147e-05 | 50.13% | 100.52% | 2.01x | ✅ |
| `keccak[hexstr]` | 3.222694550387988e-05 | 1.4794840416377276e-05 | 54.09% | 117.83% | 2.18x | ✅ |
| `keccak[int]` | 7.103538457743399e-05 | 1.3555162705080034e-05 | 80.92% | 424.05% | 5.24x | ✅ |
| `keccak[text]` | 2.813640311646581e-05 | 1.3323962915983675e-05 | 52.65% | 111.17% | 2.11x | ✅ |
