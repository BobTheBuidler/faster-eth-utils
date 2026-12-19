#### [faster_eth_utils.humanize](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/faster_eth_utils/humanize.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/renovate/cchecksum-0.x/benchmarks/test_humanize_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `humanize_bytes[32-bytes]` | 2.7376614066776853e-06 | 2.0516452689764933e-06 | 25.06% | 33.44% | 1.33x | ✅ |
| `humanize_bytes[empty]` | 8.944858525784309e-07 | 7.346545242742703e-07 | 17.87% | 21.76% | 1.22x | ✅ |
| `humanize_bytes[long]` | 2.7920907913543555e-06 | 2.080899303836843e-06 | 25.47% | 34.18% | 1.34x | ✅ |
| `humanize_bytes[short]` | 1.2340718748520474e-06 | 1.0134557325700054e-06 | 17.88% | 21.77% | 1.22x | ✅ |
| `humanize_hash[32-bytes]` | 2.907384897481426e-06 | 2.056796308275461e-06 | 29.26% | 41.36% | 1.41x | ✅ |
| `humanize_hash[empty]` | 1.0800088950955906e-06 | 7.385417321560279e-07 | 31.62% | 46.24% | 1.46x | ✅ |
| `humanize_hash[long]` | 2.968867522772271e-06 | 2.0883732351798867e-06 | 29.66% | 42.16% | 1.42x | ✅ |
| `humanize_hash[short]` | 1.4010973027538114e-06 | 9.360125250122746e-07 | 33.19% | 49.69% | 1.50x | ✅ |
| `humanize_hexstr[empty]` | 1.220042771161138e-06 | 5.215024874842067e-07 | 57.26% | 133.95% | 2.34x | ✅ |
| `humanize_hexstr[short-0x]` | 3.2554070790265902e-06 | 2.121281750707577e-06 | 34.84% | 53.46% | 1.53x | ✅ |
| `humanize_hexstr[short-no-0x]` | 2.7008892327405268e-06 | 1.7294630077772138e-06 | 35.97% | 56.17% | 1.56x | ✅ |
| `humanize_hexstr[very-long-0x]` | 3.2458388673536417e-06 | 2.1189830208022183e-06 | 34.72% | 53.18% | 1.53x | ✅ |
| `humanize_hexstr[very-long-no-0x]` | 2.7222415326372803e-06 | 1.7175018340199448e-06 | 36.91% | 58.50% | 1.59x | ✅ |
| `humanize_integer_sequence[consecutive]` | 2.4227361178656075e-05 | 1.988773385235357e-05 | 17.91% | 21.82% | 1.22x | ✅ |
| `humanize_integer_sequence[disjoint]` | 2.9251091004401804e-05 | 2.4546813179322532e-05 | 16.08% | 19.16% | 1.19x | ✅ |
| `humanize_integer_sequence[empty]` | 8.156374616444946e-07 | 4.988057844771613e-07 | 38.84% | 63.52% | 1.64x | ✅ |
| `humanize_integer_sequence[mixed]` | 3.632714640390917e-05 | 3.223381807428762e-05 | 11.27% | 12.70% | 1.13x | ✅ |
| `humanize_integer_sequence[single]` | 2.1126928244361662e-05 | 1.6521465144030745e-05 | 21.80% | 27.88% | 1.28x | ✅ |
| `humanize_integer_sequence[two-consecutive-ranges]` | 3.2536721879833994e-05 | 2.8485868646237482e-05 | 12.45% | 14.22% | 1.14x | ✅ |
| `humanize_ipfs_uri[valid-cidv0]` | 4.671092059629778e-05 | 4.494909456284137e-05 | 3.77% | 3.92% | 1.04x | ✅ |
| `humanize_seconds[fifty-nine-seconds]` | 1.5060271248585196e-05 | 1.2928185589737528e-05 | 14.16% | 16.49% | 1.16x | ✅ |
| `humanize_seconds[negative]` | 1.9409942617655677e-05 | 1.1769455528111812e-05 | 39.36% | 64.92% | 1.65x | ✅ |
| `humanize_seconds[one-hour-one-minute-one-second]` | 2.3440561463042874e-05 | 1.396866344653971e-05 | 40.41% | 67.81% | 1.68x | ✅ |
| `humanize_seconds[one-hour]` | 1.4621614874534373e-05 | 1.1923688102218265e-05 | 18.45% | 22.63% | 1.23x | ✅ |
| `humanize_seconds[one-minute]` | 1.4475884792309707e-05 | 1.235183652544399e-05 | 14.67% | 17.20% | 1.17x | ✅ |
| `humanize_seconds[one-second]` | 1.5063426133756404e-05 | 1.2906519532903497e-05 | 14.32% | 16.71% | 1.17x | ✅ |
| `humanize_seconds[zero]` | 7.873303792347585e-07 | 5.711534799420976e-07 | 27.46% | 37.85% | 1.38x | ✅ |
| `humanize_wei[ether]` | 0.004796085660195035 | 0.0047772609170762025 | 0.39% | 0.39% | 1.00x | ✅ |
| `humanize_wei[gwei]` | 0.004765382775609096 | 0.0047640146778858885 | 0.03% | 0.03% | 1.00x | ✅ |
| `humanize_wei[wei]` | 0.004762958119618798 | 0.004774910124402893 | -0.25% | -0.25% | 1.00x | ❌ |
| `humanize_wei[zero]` | 3.934197573171663e-06 | 2.596969692910838e-06 | 33.99% | 51.49% | 1.51x | ✅ |
| `is_ipfs_uri[empty]` | 1.2346943143441899e-05 | 1.2648708890219991e-05 | -2.44% | -2.39% | 0.98x | ❌ |
| `is_ipfs_uri[invalid-cid]` | 2.241306304011218e-05 | 2.2161137869853443e-05 | 1.12% | 1.14% | 1.01x | ✅ |
| `is_ipfs_uri[not-ipfs]` | 2.0468256005949568e-05 | 2.064391957850092e-05 | -0.86% | -0.85% | 0.99x | ❌ |
| `is_ipfs_uri[valid-cidv0]` | 2.2909459034980193e-05 | 2.2588493184855508e-05 | 1.40% | 1.42% | 1.01x | ✅ |
