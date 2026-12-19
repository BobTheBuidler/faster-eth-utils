#### [faster_eth_utils.humanize](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/faster_eth_utils/humanize.py) - [view benchmarks](https://github.com/BobTheBuidler/faster-eth-utils/blob/fix/validation-error-non-native-class/benchmarks/test_humanize_benchmarks.py)

| Function | Reference Mean | Faster Mean | % Change | Speedup (%) | x Faster | Faster |
|----------|---------------|-------------|----------|-------------|----------|--------|
| `humanize_bytes[32-bytes]` | 2.783409366101945e-06 | 2.0900350164246365e-06 | 24.91% | 33.18% | 1.33x | ✅ |
| `humanize_bytes[empty]` | 9.18267351280595e-07 | 7.447217902460136e-07 | 18.90% | 23.30% | 1.23x | ✅ |
| `humanize_bytes[long]` | 2.8512986054832556e-06 | 2.1403208234631474e-06 | 24.94% | 33.22% | 1.33x | ✅ |
| `humanize_bytes[short]` | 1.2666756907775275e-06 | 9.5482697631699e-07 | 24.62% | 32.66% | 1.33x | ✅ |
| `humanize_hash[32-bytes]` | 2.932737861943732e-06 | 2.0941869872464405e-06 | 28.59% | 40.04% | 1.40x | ✅ |
| `humanize_hash[empty]` | 1.1096409333914134e-06 | 7.540277167474153e-07 | 32.05% | 47.16% | 1.47x | ✅ |
| `humanize_hash[long]` | 3.0103798364404916e-06 | 2.135319663269047e-06 | 29.07% | 40.98% | 1.41x | ✅ |
| `humanize_hash[short]` | 1.4257610117946136e-06 | 9.3770507275233e-07 | 34.23% | 52.05% | 1.52x | ✅ |
| `humanize_hexstr[empty]` | 1.253252286660893e-06 | 5.351845610803257e-07 | 57.30% | 134.17% | 2.34x | ✅ |
| `humanize_hexstr[short-0x]` | 3.3795386858845875e-06 | 2.198266378752807e-06 | 34.95% | 53.74% | 1.54x | ✅ |
| `humanize_hexstr[short-no-0x]` | 2.7815073623042604e-06 | 1.7694758933155705e-06 | 36.38% | 57.19% | 1.57x | ✅ |
| `humanize_hexstr[very-long-0x]` | 3.3390562898143265e-06 | 2.1686453675965274e-06 | 35.05% | 53.97% | 1.54x | ✅ |
| `humanize_hexstr[very-long-no-0x]` | 2.7713813817449506e-06 | 1.773403285176317e-06 | 36.01% | 56.27% | 1.56x | ✅ |
| `humanize_integer_sequence[consecutive]` | 2.4901070182396598e-05 | 2.037345970705798e-05 | 18.18% | 22.22% | 1.22x | ✅ |
| `humanize_integer_sequence[disjoint]` | 2.991884732045903e-05 | 2.506512141289465e-05 | 16.22% | 19.36% | 1.19x | ✅ |
| `humanize_integer_sequence[empty]` | 7.06678223687339e-07 | 5.126809050886152e-07 | 27.45% | 37.84% | 1.38x | ✅ |
| `humanize_integer_sequence[mixed]` | 3.681964445962274e-05 | 3.316917913073134e-05 | 9.91% | 11.01% | 1.11x | ✅ |
| `humanize_integer_sequence[single]` | 2.15026110098779e-05 | 1.71882456312967e-05 | 20.06% | 25.10% | 1.25x | ✅ |
| `humanize_integer_sequence[two-consecutive-ranges]` | 3.346135066678999e-05 | 2.904550235881575e-05 | 13.20% | 15.20% | 1.15x | ✅ |
| `humanize_ipfs_uri[valid-cidv0]` | 4.728004501429464e-05 | 4.63598303256941e-05 | 1.95% | 1.98% | 1.02x | ✅ |
| `humanize_seconds[fifty-nine-seconds]` | 1.5356187205419054e-05 | 1.3281402613707915e-05 | 13.51% | 15.62% | 1.16x | ✅ |
| `humanize_seconds[negative]` | 1.9795866521441853e-05 | 1.2839678230625206e-05 | 35.14% | 54.18% | 1.54x | ✅ |
| `humanize_seconds[one-hour-one-minute-one-second]` | 2.355809499013237e-05 | 1.4250222875170323e-05 | 39.51% | 65.32% | 1.65x | ✅ |
| `humanize_seconds[one-hour]` | 1.5153524910477347e-05 | 1.218836479739201e-05 | 19.57% | 24.33% | 1.24x | ✅ |
| `humanize_seconds[one-minute]` | 1.4704431229719878e-05 | 1.2703986706993814e-05 | 13.60% | 15.75% | 1.16x | ✅ |
| `humanize_seconds[one-second]` | 1.5593177110360047e-05 | 1.3482611926857226e-05 | 13.54% | 15.65% | 1.16x | ✅ |
| `humanize_seconds[zero]` | 8.011907955662017e-07 | 5.86679026731341e-07 | 26.77% | 36.56% | 1.37x | ✅ |
| `humanize_wei[ether]` | 0.004900486185930212 | 0.004915060554454255 | -0.30% | -0.30% | 1.00x | ❌ |
| `humanize_wei[gwei]` | 0.004889880782610617 | 0.004892321411767128 | -0.05% | -0.05% | 1.00x | ❌ |
| `humanize_wei[wei]` | 0.004882398050508206 | 0.004902752473171637 | -0.42% | -0.42% | 1.00x | ❌ |
| `humanize_wei[zero]` | 4.061761348757593e-06 | 2.677347796670979e-06 | 34.08% | 51.71% | 1.52x | ✅ |
| `is_ipfs_uri[empty]` | 1.2704817109453559e-05 | 1.2747437084858826e-05 | -0.34% | -0.33% | 1.00x | ❌ |
| `is_ipfs_uri[invalid-cid]` | 2.2972204863127367e-05 | 2.2843949044501316e-05 | 0.56% | 0.56% | 1.01x | ✅ |
| `is_ipfs_uri[not-ipfs]` | 2.0954567403447723e-05 | 2.1217977290109438e-05 | -1.26% | -1.24% | 0.99x | ❌ |
| `is_ipfs_uri[valid-cidv0]` | 2.3718503934301632e-05 | 2.3282147871390603e-05 | 1.84% | 1.87% | 1.02x | ✅ |
