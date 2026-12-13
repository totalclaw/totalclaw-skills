---
name: "eric51-ollama-x-z-image-turbo"
description: "Génère des images via Ollama (modèle x/z-image-turbo) et les envoie sur WhatsApp."
description_zh: "通过 Ollama（模型 x/z-image-turbo）生成图像并发送到 WhatsApp。"
description_ar: "ينشئ صورًا عبر Ollama (نموذج x/z-image-turbo) ويرسلها إلى WhatsApp."
description_ms: "Menjana imej melalui Ollama (model x/z-image-turbo) dan menghantarnya ke WhatsApp."
description_vi: "Tạo hình ảnh qua Ollama (mô hình x/z-image-turbo) và gửi lên WhatsApp."
---

# Ollama x/z-image-turbo Skill

## Description
Génère des images via **Ollama** (modèle `x/z-image-turbo`) et les envoie sur WhatsApp.

## Déclenchement
Quand l'utilisateur demande de **générer/créer/dessiner une image** (ou variantes), suivre ces étapes :

### Étape 1 — Générer l'image
Exécuter via `exec` avec **pty=true** (obligatoire) :
```bash
python3 /Users/openclaw/.openclaw/skills/ollama-x-z-image-turbo/runner.py \
  --prompt "<PROMPT>" \
  --width 1024 --height 1024 --steps 20 \
  --out /Users/openclaw/.openclaw/workspace/tmp/ollama_image.png -v
```

**Important** :
- `pty=true` est **obligatoire** (Ollama nécessite un TTY)
- `timeout=120` minimum recommandé
- Ajuster `--width`, `--height`, `--steps` selon la demande

### Étape 2 — Envoyer sur WhatsApp
Utiliser l'outil **message** :
```
action: send
channel: whatsapp
to: <numéro>
message: <légende>
filePath: /Users/openclaw/.openclaw/workspace/tmp/ollama_image.png
```

## Paramètres disponibles
| Paramètre   | Défaut | Description                     |
|-------------|--------|---------------------------------|
| --prompt    | requis | Description de l'image          |
| --width     | 1024   | Largeur en pixels               |
| --height    | 1024   | Hauteur en pixels               |
| --steps     | 20     | Étapes de débruitage            |
| --seed      | aléa   | Graine pour reproductibilité    |
| --negative  | aucun  | Prompt négatif                  |
| --timeout   | 300    | Timeout en secondes             |

## Exemples de demandes utilisateur
- "Génère une image d'un chat astronaute"
- "Crée-moi une illustration d'un coucher de soleil"
- "Dessine un robot dans une forêt"
- "Fais une image de …"

## Prérequis
- Ollama actif sur `http://127.0.0.1:11434`
- Modèle installé : `x/z-image-turbo:latest`

---

## 中文说明

# Ollama x/z-image-turbo 技能

## 描述
通过 **Ollama**（模型 `x/z-image-turbo`）生成图像，并将其发送到 WhatsApp。

## 触发条件
当用户请求**生成/创建/绘制图像**（或类似说法）时，按以下步骤操作：

### 步骤 1 — 生成图像
通过 `exec` 执行，且 **pty=true**（必需）：
```bash
python3 /Users/openclaw/.openclaw/skills/ollama-x-z-image-turbo/runner.py \
  --prompt "<PROMPT>" \
  --width 1024 --height 1024 --steps 20 \
  --out /Users/openclaw/.openclaw/workspace/tmp/ollama_image.png -v
```

**重要事项**：
- `pty=true` 是**必需的**（Ollama 需要 TTY）
- 建议 `timeout=120` 起步
- 根据请求调整 `--width`、`--height`、`--steps`

### 步骤 2 — 发送到 WhatsApp
使用 **message** 工具：
```
action: send
channel: whatsapp
to: <numéro>
message: <légende>
filePath: /Users/openclaw/.openclaw/workspace/tmp/ollama_image.png
```

## 可用参数
| 参数        | 默认值 | 描述                            |
|-------------|--------|---------------------------------|
| --prompt    | 必填   | 图像描述                        |
| --width     | 1024   | 宽度（像素）                    |
| --height    | 1024   | 高度（像素）                    |
| --steps     | 20     | 去噪步数                        |
| --seed      | 随机   | 用于可复现的随机种子            |
| --negative  | 无     | 负向提示词                      |
| --timeout   | 300    | 超时（秒）                      |

## 用户请求示例
- "生成一张宇航员猫咪的图像"
- "给我画一幅日落的插画"
- "画一个森林中的机器人"
- "做一张……的图像"

## 前提条件
- Ollama 在 `http://127.0.0.1:11434` 上运行
- 已安装模型：`x/z-image-turbo:latest`
