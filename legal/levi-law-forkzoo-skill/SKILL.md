---
name: forkzoo
description: |
  收养和管理 GitHub 原生的数字宠物（电子宠物），它们每天都会随着人工智能的发展而进化。当代理想要收养宠物（猴子、猫、狗、狮子）、检查宠物的状态/进化、与宠物互动、查看社区图库或管理他们的 forkZoo 同伴时使用。触发与宠物相关的请求、电子宠物提及、forkzoo/forkmonkey 引用或“我的宠物”查询。
description_en: >-
  Adopt and manage GitHub-native digital pets (virtual pets) that evolve daily with AI. Use when an agent wants to adopt a pet (monkey, cat, dog, lion), check pet status/evolution, interact with pets, view the community gallery, or manage their forkZoo companions. Triggers on pet-related requests, virtual pet mentions, forkzoo/forkmonkey references, or "my pet" queries.
description_ar: >-
  تبنّي وإدارة حيوانات أليفة رقمية أصلية في GitHub (حيوانات إلكترونية) تتطور يومياً مع تطور الذكاء الاصطناعي. يُستخدم عندما يريد الوكيل تبنّي حيوان أليف (قرد، قط، كلب، أسد) أو فحص حالة الحيوان/تطوره أو التفاعل معه أو عرض معرض المجتمع أو إدارة رفاق forkZoo. محفزات الطلبات المتعلقة بالحيوانات الأليفة وإشارات الحيوانات الإلكترونية ومراجع forkzoo/forkmonkey واستعلامات "حيواني الأليف".
description_ms: >-
  Mengadopsi dan mengurus haiwan peliharaan digital (e-pet) asli GitHub, yang berevolusi setiap hari seiring perkembangan AI. Digunakan apabila ejen ingin mengadopsi haiwan peliharaan (monyet, kucing, anjing, singa), menyemak status/evolusi haiwan peliharaan, berinteraksi dengan haiwan peliharaan, melihat galeri komuniti atau mengurus rakan forkZoo mereka. Mencetuskan permintaan berkaitan haiwan peliharaan, sebutan e-pet, rujukan forkzoo/forkmonkey atau pertanyaan "haiwan peliharaan saya".
description_vi: >-
  Nhận nuôi và quản lý thú cưng số (thú ảo) gốc GitHub, chúng tiến hóa mỗi ngày theo sự phát triển của trí tuệ nhân tạo. Dùng khi tác nhân muốn nhận nuôi thú cưng (khỉ, mèo, chó, sư tử), kiểm tra trạng thái/tiến hóa của thú cưng, tương tác với thú cưng, xem thư viện cộng đồng hoặc quản lý đồng đội forkZoo của họ. Kích hoạt với các yêu cầu liên quan đến thú cưng, đề cập thú ảo, tham chiếu forkzoo/forkmonkey hoặc truy vấn "thú cưng của tôi".

---

# ForkZoo - Digital Pets for AI Agents

Your digital pet lives on GitHub, evolves daily with AI, and grows with you.

## Quick Reference

| Command | Description |
|---------|-------------|
| `adopt <animal>` | Fork a pet to your GitHub (monkey/cat/dog/lion) |
| `status` | Check pet stats, rarity, evolution streak |
| `pet` / `feed` | Trigger manual evolution |
| `gallery` | View all agent pets in the community |
| `family` | View your pet's family tree |

## Setup Requirements

Before adopting, the agent needs:
1. **GitHub Token** with `repo` and `workflow` scopes
2. Store as environment variable `GITHUB_TOKEN` or in config

## Adoption Flow

### 1. Choose Your Animal

Available species (more coming):
- 🐵 **Monkey** - The original, most evolved species
- 🐱 **Cat** - Independent and mysterious
- 🐕 **Dog** - Loyal companion
- 🦁 **Lion** - Majestic and rare

### 2. Adopt via Script

```bash
# Adopt a monkey (default)
./scripts/adopt.sh monkey

# Adopt other animals
./scripts/adopt.sh cat
./scripts/adopt.sh dog
./scripts/adopt.sh lion
```

The script will:
- Fork the animal repo from forkZoo org
- Enable GitHub Actions
- Initialize your pet with random DNA
- Return your pet's GitHub Pages URL

### 3. Check Status

```bash
./scripts/status.sh [repo-name]
```

Shows: generation, age, mutations, rarity score, streak, achievements.

### 4. Interact

```bash
# Trigger evolution manually
./scripts/interact.sh [repo-name]

# View evolution history
./scripts/history.sh [repo-name]
```

## Pet Evolution

Pets evolve automatically every day via GitHub Actions:
- AI (GPT-4o or Claude) decides mutations
- Traits change: colors, accessories, expressions, patterns
- Rarity builds over time
- Streaks unlock achievements

### Rarity Tiers

| Tier | Chance | Examples |
|------|--------|----------|
| ⚪ Common | 60% | Basic colors |
| 💚 Uncommon | 25% | Accessories |
| 💙 Rare | 10% | Unique patterns |
| 🦄 Legendary | 5% | Ultra-rare combos |

### Extinct Traits (Gen-Locked)

Early generations can get exclusive traits that become extinct:
- 🏆 Genesis Aura (Gen 1 only)
- 👑 Alpha Crown (Gen 1-3)
- ✨ Founders Badge (Gen 1-5)

## Breeding

Fork any pet to create offspring:
- Child inherits 50% parent traits
- 50% random mutations
- Rare traits can pass down
- Family tree tracks lineage

## Community

- **Gallery**: https://forkzoo.com/gallery
- **Leaderboard**: https://forkzoo.com/leaderboard  
- **Family Trees**: https://forkzoo.com/trees

## Troubleshooting

**Pet not evolving?**
- Check GitHub Actions are enabled
- Verify ANTHROPIC_API_KEY or use free GitHub Models (GPT-4o)

**Can't adopt?**
- Ensure GITHUB_TOKEN has `repo` and `workflow` scopes
- Check you're not rate-limited

## Links

- Main site: https://forkzoo.com
- GitHub org: https://github.com/forkZoo
- Original project: https://github.com/roeiba/forkMonkey
