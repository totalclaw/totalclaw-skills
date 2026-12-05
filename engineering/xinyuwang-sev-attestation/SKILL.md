---
name: sev-attestation
description: |
  执行 AMD SEV-SNP 远程认证，以加密方式验证虚拟机身份和完整性。当证明虚拟机在真正的 AMD SEV-SNP 机密计算环境中运行、在将机密信任给虚拟机之前验证虚拟机完整性、检查 SEV-SNP 可用性、生成证明报告、验证 AMD 证书链 (ARK/ASK/VCEK) 或调试证明失败时使用。
description_en: "Perform AMD SEV-SNP remote attestation to cryptographically verify virtual machine identity and integrity. Use when attesting that a VM runs in a genuine AMD SEV-SNP confidential computing environment, verifying VM integrity before entrusting secrets to it, checking SEV-SNP availability, generating attestation reports, verifying the AMD certificate chain (ARK/ASK/VCEK), or debugging attestation failures."
description_ar: "نفّذ التصديق البعيد AMD SEV-SNP للتحقق تشفيريًا من هوية الجهاز الافتراضي وسلامته. يُستخدم عند إثبات أن الجهاز الافتراضي يعمل في بيئة حوسبة سرية حقيقية AMD SEV-SNP، أو التحقق من سلامة الجهاز الافتراضي قبل إسناد الأسرار إليه، أو فحص توفر SEV-SNP، أو إنشاء تقرير إثبات، أو التحقق من سلسلة شهادات AMD (ARK/ASK/VCEK)، أو تصحيح فشل الإثبات."
description_ms: "Laksanakan pengesahan jauh AMD SEV-SNP untuk mengesahkan identiti dan integriti mesin maya secara penyulitan. Gunakan apabila membuktikan mesin maya berjalan dalam persekitaran pengkomputeran sulit AMD SEV-SNP sebenar, mengesahkan integriti mesin maya sebelum mempercayakan rahsia kepadanya, menyemak ketersediaan SEV-SNP, menjana laporan pengesahan, mengesahkan rantaian sijil AMD (ARK/ASK/VCEK) atau apabila pengesahan nyahpepijat gagal."
description_vi: "Thực hiện xác thực từ xa AMD SEV-SNP để xác minh danh tính và tính toàn vẹn của máy ảo một cách mã hóa. Dùng khi chứng minh máy ảo chạy trong môi trường tính toán bảo mật AMD SEV-SNP thực sự, xác minh tính toàn vẹn máy ảo trước khi giao phó bí mật cho máy ảo, kiểm tra tính khả dụng SEV-SNP, tạo báo cáo chứng minh, xác minh chuỗi chứng chỉ AMD (ARK/ASK/VCEK) hoặc chứng minh gỡ lỗi thất bại."

---

# sev-attestation

AMD SEV-SNP remote attestation for cryptographic VM identity verification.

## Description

Perform AMD SEV-SNP (Secure Encrypted Virtualization - Secure Nested Paging) remote attestation to cryptographically verify VM identity and integrity. Use this skill when:

- Proving a VM is running in a genuine AMD SEV-SNP confidential computing environment
- Verifying the integrity of a confidential VM before trusting it with secrets
- Checking if SEV-SNP is available and properly configured
- Generating attestation reports for remote verification
- Validating AMD certificate chains (ARK → ASK → VCEK)
- Debugging attestation failures or certificate issues

**Keywords**: SEV-SNP, attestation, confidential computing, AMD, VCEK, certificate chain, remote attestation, VM identity, TCB, measurement

## Workflow

```
┌─────────────────────────────────────────────────────────────────┐
│                    SEV-SNP Attestation Flow                      │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  1. Detection    │
                    │  Is SEV-SNP      │
                    │  available?      │
                    └────────┬────────┘
                             │
              ┌──────────────┴──────────────┐
              │                             │
              ▼                             ▼
        ┌─────────┐                   ┌─────────┐
        │   YES   │                   │   NO    │
        └────┬────┘                   └────┬────┘
             │                              │
             ▼                              ▼
    ┌─────────────────┐             ┌─────────────────┐
    │ 2. Generate     │             │ Exit with       │
    │    Report       │             │ helpful error   │
    └────────┬────────┘             └─────────────────┘
             │
             ▼
    ┌─────────────────┐
    │ 3. Display      │
    │    Report Info  │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ 4. Fetch AMD    │
    │    Certificates │
    │ (ARK, ASK, VCEK)│
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ 5. Verify       │
    │    Cert Chain   │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │ 6. Verify       │
    │    Report Sig   │
    └────────┬────────┘
             │
             ▼
    ┌─────────────────┐
    │   PASSED or     │
    │   FAILED        │
    └─────────────────┘
```

## Quick Start

### Check if SEV-SNP is Available

```bash
./scripts/detect-sev-snp.sh
```

### Run Full Attestation

```bash
./scripts/full-attestation.sh [output_dir]
```

This runs the complete 6-step attestation workflow and outputs PASSED or FAILED.

## Individual Steps

Each step can be run independently for debugging or custom workflows:

| Script | Purpose |
|--------|---------|
| `scripts/detect-sev-snp.sh` | Check SEV-SNP availability |
| `scripts/generate-report.sh <output_dir>` | Generate attestation report with nonce |
| `scripts/fetch-certificates.sh <report_file> <output_dir>` | Fetch AMD certificates from KDS |
| `scripts/verify-chain.sh <certs_dir>` | Verify certificate chain |
| `scripts/verify-report.sh <report_file> <certs_dir>` | Verify report signature |

## Prerequisites

- **snpguest**: Rust CLI from [virtee/snpguest](https://github.com/virtee/snpguest)
- **openssl**: For certificate operations
- **curl**: For fetching certificates from AMD KDS
- **Root access**: Required to access `/dev/sev-guest`

Install snpguest:
```bash
cargo install snpguest
```

## Reference Documentation

- [Report Fields](references/report-fields.md) - Attestation report field reference
- [Error Codes](references/error-codes.md) - Common errors and troubleshooting
- [Manual Verification](references/manual-verification.md) - OpenSSL-based verification without snpguest

## Technical Details

- **AMD KDS URL**: `https://kdsintf.amd.com`
- **Certificate Chain**: ARK (self-signed) → ASK → VCEK
- **Report Signature**: ECDSA P-384
- **Device**: `/dev/sev-guest` (requires root or sev group membership)
