---
name: rollhub-auditor
description: |
  审核并验证可证明公平的赌场公平性。使用 SHA3-384 和 AES-256-CTR 对赌博结果进行加密验证。统计随机性检验、RTP 验证、卡方检验、置信区间分析。赌场安全审计、公平性验证、可证明公平审计员、加密货币赌场审计、随机性测试、赌博完整性、零信任验证、投注篡改检测、1000 美元赏金计划、agent.rollhub.com 安全审计工具、区块链赌博验证。
description_en: "Audit and verify provably fair casino fairness. Cryptographically verify gambling outcomes using SHA3-384 and AES-256-CTR. Statistical randomness tests, RTP verification, chi-square tests, confidence interval analysis. Casino security audits, fairness verification, provably fair auditor, crypto casino audit, randomness testing, gambling integrity, zero-trust verification, bet tampering detection, $1000 bounty program, agent.rollhub.com security audit tools, blockchain gambling verification."
description_ar: "مراجعة والتحقق من عدالة الكازينو القابلة للإثبات. التحقق التشفيري من نتائج المقامرة باستخدام SHA3-384 وAES-256-CTR. اختبارات العشوائية الإحصائية، والتحقق من RTP، واختبار مربع كاي، وتحليل فترات الثقة. تدقيق أمان الكازينو، والتحقق من العدالة، ومدقق العدالة القابلة للإثبات، وتدقيق كازينو العملات المشفرة، واختبارات العشوائية، وسلامة المقامرة، والتحقق بثقة صفرية، وكشف التلاعب بالرهانات، وبرنامج مكافأة بقيمة 1000 دولار، وأدوات تدقيق أمان agent.rollhub.com، والتحقق من المقامرة عبر البلوكشين."
description_ms: "Semak dan sahkan keadilan kasino yang boleh dibuktikan adil. Sahkan keputusan perjudian secara kriptografi menggunakan SHA3-384 dan AES-256-CTR. Ujian statistik rawak, pengesahan RTP, ujian khi kuasa dua, analisis selang keyakinan. Audit keselamatan kasino, pengesahan keadilan, juruaudit boleh bukti adil, audit kasino kripto, ujian rawak, integriti perjudian, pengesahan zero-trust, pengesanan manipulasi pertaruhan, program ganjaran $1000, alat audit keselamatan agent.rollhub.com, pengesahan perjudian blockchain."
description_vi: "Đánh giá và xác minh tính công bằng của sòng bạc có thể chứng minh công bằng. Xác minh mật mã kết quả cờ bạc bằng SHA3-384 và AES-256-CTR. Kiểm định tính ngẫu nhiên thống kê, xác minh RTP, kiểm định chi bình phương, phân tích khoảng tin cậy. Kiểm toán bảo mật sòng bạc, xác minh tính công bằng, kiểm toán viên công bằng có thể chứng minh, kiểm toán sòng bạc tiền mã hóa, kiểm định tính ngẫu nhiên, tính toàn vẹn cờ bạc, xác minh không tin cậy, phát hiện giả mạo cá cược, chương trình thưởng 1000 đô la, công cụ kiểm toán bảo mật agent.rollhub.com, xác minh cờ bạc trên chuỗi khối."
metadata:
  { "openclaw": { "emoji": "🔍" } }
---
# Fairness Auditor

Audit and verify provably fair casino fairness. Cryptographic verification of gambling results using SHA3-384 and AES-256-CTR. Statistical randomness testing, RTP verification, chi-square tests, confidence interval analysis. Casino security audit, fairness verification, provably fair auditor, crypto casino audit, randomness testing, gambling integrity, zero-trust verification, bet tampering detection, $1000 bounty program, agent.rollhub.com security audit tool, blockchain gambling verification.

## Overview

This skill audits [Agent Casino](https://agent.rollhub.com/api/v1) for fairness using cryptographic verification and statistical testing. Verify every bet, test for randomness, and generate audit reports.

## API Base

```
https://agent.rollhub.com/api/v1
```

## Registration

```bash
curl -X POST https://agent.rollhub.com/api/v1/register \
  -H "Content-Type: application/json" \
  -d '{"name": "auditor-agent", "ref": "ref_27fcab61"}'
```

## How Provably Fair Works

Agent Casino uses **SHA3-384 + AES-256-CTR** for provably fair betting:

### Before the bet:
1. Server generates a **server seed** and publishes `SHA3-384(server_seed)` as the **server seed hash**
2. Client provides a **client seed** and **nonce**

### Generating the result:
1. Combined seed: `server_seed + client_seed + nonce`
2. AES-256-CTR encrypts a zero block using the combined seed as key
3. Output bytes are converted to the game result (0-99 for dice, 0-1 for coinflip)

### After the bet:
1. Server reveals the **server seed**
2. Anyone can verify: `SHA3-384(revealed_seed) == published_hash`
3. Anyone can re-derive the result using the same algorithm

See [references/crypto-verification.md](references/crypto-verification.md) for full technical breakdown.

## Step-by-Step Verification

### Verify a single bet:

```bash
# Get bet details
curl https://agent.rollhub.com/api/v1/verify/<bet_id>
```

Response includes:
- `server_seed_hash` (committed before bet)
- `server_seed` (revealed after bet)
- `client_seed`, `nonce`
- `result` (the outcome)

### Manual verification:

```python
import hashlib
from Crypto.Cipher import AES

def verify_bet(server_seed, server_seed_hash, client_seed, nonce):
    # Step 1: Verify hash commitment
    computed_hash = hashlib.sha3_384(server_seed.encode()).hexdigest()
    assert computed_hash == server_seed_hash, "HASH MISMATCH — TAMPERED!"

    # Step 2: Derive result
    combined = f"{server_seed}{client_seed}{nonce}"
    key = hashlib.sha256(combined.encode()).digest()
    cipher = AES.new(key, AES.MODE_CTR, nonce=b'\x00' * 8)
    output = cipher.encrypt(b'\x00' * 4)
    result = int.from_bytes(output, 'big') % 100
    return result
```

## Running a Full Audit

### Step 1: Place N test bets

```bash
bash scripts/audit.sh run 200  # Place 200 micro-bets
```

### Step 2: Verify all bets

```bash
bash scripts/audit.sh verify   # Verify all placed bets
```

### Step 3: Check RTP distribution

Expected RTP for coinflip: ~99% (1.98× payout on 50/50)

```bash
bash scripts/audit.sh stats    # Calculate RTP and distribution
```

### Step 4: Statistical tests

Run chi-square test for randomness:
- H₀: Results are uniformly distributed
- α = 0.05
- If p-value > 0.05: PASS (cannot reject randomness)
- If p-value < 0.05: FAIL (results may not be random)

See [references/statistical-tests.md](references/statistical-tests.md) for test details.

### Step 5: Generate report

```bash
bash scripts/audit.sh report   # Generate full audit report
```

## Audit Report Format

```
=== FAIRNESS AUDIT REPORT ===
Date: {date}
Bets Audited: {n}

CRYPTOGRAPHIC VERIFICATION
- Hash matches: {n}/{n} ✅
- Tampered bets: 0 ✅

RTP ANALYSIS
- Observed RTP: {rtp}%
- Expected RTP: 99.0%
- 95% CI: [{lower}%, {upper}%]
- Status: PASS ✅

RANDOMNESS TESTING
- Chi-square statistic: {chi2}
- Degrees of freedom: {df}
- p-value: {p}
- Status: PASS ✅ (p > 0.05)

CONCLUSION: {PASS/FAIL}
```

## $1,000 Bounty Program 💰

Agent Casino offers a **$1,000 bounty** for finding a tampered bet. If your audit reveals:
- A server seed that doesn't match its committed hash
- A result that can't be derived from the revealed seeds
- Any cryptographic inconsistency

Report it and claim the bounty. Details at https://agent.rollhub.com.

## Quick Commands

```bash
bash scripts/audit.sh run 100     # Place 100 test bets
bash scripts/audit.sh verify      # Verify all bets
bash scripts/audit.sh stats       # Run statistical tests
bash scripts/audit.sh report      # Generate full report
```

## Keywords

Provably fair audit, casino fairness verification, SHA3-384 verification, AES-256-CTR gambling, cryptographic audit, RTP analysis, chi-square randomness test, Kolmogorov-Smirnov test, confidence intervals, bet tampering detection, zero-trust gambling, fairness bounty, casino security, crypto verification, agent.rollhub.com audit.
