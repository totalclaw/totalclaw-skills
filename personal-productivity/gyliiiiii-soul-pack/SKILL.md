---
name: soul-pack
description: |
  为 OpenClaw 代理导出和导入 SOUL 包。在创建可重用角色包 (SOUL.md + Preview.md + manifest.json)、将 Soul 包安装到新的/现有代理工作区或批量列出 Soul 市场工作流程的本地 Soul 包时使用。
description_en: "Export and import SOUL packages for OpenClaw agents. Use when creating reusable role packages (SOUL.md + Preview.md + manifest.json), installing Soul packages into new/existing agent workspaces, or batch-listing local Soul packages for Soul marketplace workflows."
description_ar: "تصدير واستيراد حزم SOUL لوكيل OpenClaw. يُستخدم عند إنشاء حزم أدوار قابلة لإعادة الاستخدام (SOUL.md + Preview.md + manifest.json)، أو تثبيت حزم Soul في مساحة عمل وكيل جديدة أو موجودة، أو سرد حزم Soul المحلية لسير عمل سوق Soul دفعةً واحدة."
description_ms: "Eksport dan import pakej SOUL untuk OpenClaw ejen. Gunakan apabila mencipta pakej Peranan boleh guna semula (SOUL.md + Preview.md + manifest.json), memasang pakej Soul ke Ruang Kerja ejen baharu/sedia ada, atau menyenaraikan pakej Soul tempatan Aliran Kerja pasaran Soul secara pukal."
description_vi: "Xuất và nhập gói SOUL cho tác nhân OpenClaw. Sử dụng khi tạo gói Vai trò có thể tái sử dụng (SOUL.md + Preview.md + manifest.json), cài đặt gói Soul vào tác nhân mới/hiện có Không gian làm việc hoặc liệt kê hàng loạt gói Soul cục bộ của quy trình chợ Soul Quy trình."

---

# Soul Pack

Use bundled scripts for deterministic behavior.

## Export soul package

```bash
bash /Users/feifei/projects/soul-pack-skill/scripts/export-soul.sh \
  --workspace /Users/feifei/.openclaw/workspace \
  --out /Users/feifei/projects/soul-packages \
  --name edith-soul
```

## Import soul package + create agent

```bash
bash /Users/feifei/projects/soul-pack-skill/scripts/import-soul.sh \
  --package /Users/feifei/projects/soul-packages/edith-soul.tar.gz \
  --agent my-soul \
  --workspace /Users/feifei/projects/agents/my-soul
```

## List local soul packages

```bash
bash /Users/feifei/projects/soul-pack-skill/scripts/list-souls.sh \
  --dir /Users/feifei/projects/soul-packages
```

## Notes
- `manifest.json` is validated against `schema/manifest.schema.v0.1.json`.
- Import does not overwrite existing SOUL.md unless `--force` is provided.
- Agent registration uses `openclaw agents add` (or reuses existing agent id).