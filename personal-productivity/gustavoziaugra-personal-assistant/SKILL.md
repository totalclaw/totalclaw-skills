---
name: personal-assistant
description: 个人每日简报和生产力助手。生成包含优先事项、习惯和自我护理提醒的晨间简报。在开始新的一天、计划任务或维持日常生活和个人发展时使用。专注于您的极简个人生产力技能。
description_en: "Personal daily briefing and productivity assistant. Generate a morning briefing with priorities, habits, and self-care reminders. Use when starting your day, planning tasks, or maintaining daily life and personal development. Focus on your minimalist personal productivity skill."
description_ar: "الإحاطة اليومية الشخصية ومساعد الإنتاجية. قم بإنشاء ملخص صباحي يتضمن الأولويات والعادات وتذكيرات الرعاية الذاتية. استخدمه عند بدء يومك أو التخطيط للمهام أو الحفاظ على الحياة اليومية والتنمية الشخصية. مهارة بسيطة تركز على إنتاجيتك الشخصية."
description_ms: "Ringkasan harian dan pembantu produktiviti peribadi. Hasilkan ringkasan pagi yang merangkumi keutamaan, tabiat dan peringatan penjagaan diri. Gunakan semasa memulakan hari baharu, merancang tugasan atau mengekalkan kehidupan harian dan pembangunan peribadi. Fokus pada produktiviti peribadi minimalis anda Kemahiran."
description_vi: "Bản tin hàng ngày và trợ lý năng suất cá nhân. Tạo bản tin buổi sáng gồm ưu tiên, thói quen và nhắc nhở tự chăm sóc. Dùng khi bắt đầu ngày mới, lập kế hoạch nhiệm vụ hoặc duy trì cuộc sống hàng ngày và phát triển cá nhân. Tập trung vào năng suất cá nhân tối giản của bạn Kỹ năng."

---

# Personal Assistant

## Overview / Visão Geral

Generate personalized daily briefings with morning motivation, priorities, habit tracking, and evening reflection. Focus on productivity and well-being with minimal complexity.

Gerencie briefings diários personalizados com motivação matinal, prioridades, hábitos e reflexão noturna. Foque em produtividade e bem-estar com complexidade mínima.

## Quick Start / Início Rápido

```bash
# Generate daily briefing
python3 scripts/daily_briefing.py --location Columbus --summary

# Save to file
python3 scripts/daily_briefing.py --output daily_briefing.json
```

## Workflow / Fluxo de Trabalho

### Morning Routine / Rotina Matinal

Start your day with a structured briefing:

1. **Motivation:** Positive start with intention / Motivação: começo positivo com intenção
2. **Weather:** Check conditions for the day / Clima: verifique condições do dia
3. **Priorities:** Set top 3 tasks / Prioridades: defina top 3 tarefas
4. **Habits:** Track daily goals / Hábitos: acompanhe metas diárias

### During the Day / Durante o Dia

Use briefing as your reference:
- Check priorities list / Verifique lista de prioridades
- Mark completed habits / Marque hábitos completados
- Take breaks and stay hydrated / Faça pausas e mantenha-se hidratado

### Evening Review / Revisão Noturna

End your day with reflection:
- What did I accomplish? / O que eu conquistei?
- What am I grateful for? / Pelo que eu sou grato?
- What could I improve? / O que eu poderia melhorar?
- Set tomorrow's priority / Defina prioridade de amanhã

## Usage / Uso

### Generate Briefing / Gerar Briefing

```bash
python3 scripts/daily_briefing.py --location Columbus --summary
```

Output:

```
📋 Daily Briefing - 2026-02-11 (Wednesday)

🌅 Good Morning!
Start your day with focus and intention.

🌡 Weather Check
Check the weather in Columbus before heading out.

🎯 Today's Focus
Top 3 priorities:
1. _____________________________
2. _____________________________
3. _____________________________

✅ Daily Habits
☐ Morning routine
☐ Hydration goals
☐ Learning time
☐ Evening review

💚 Self-Care
Remember to take breaks and stay hydrated.

🌙 Evening Review
1. What did I accomplish today?
2. What am I grateful for?
3. What could I have done better?
4. Tomorrow's top priority?
```

### Parameters / Parâmetros

| Parameter | Description | Descrição | Default |
|-----------|-------------|-------------|----------|
| `--location` | Your city / Sua cidade | Columbus | `--location Miami` |
| `--output` | Output file / Arquivo de saída | daily_briefing.json | `--output briefing.json` |
| `--summary` | Print readable output / Imprimir saída legível | false | `--summary` |

## Daily Automation / Automação Diária

Set up morning briefings with OpenClaw cron:

```bash
# Every day at 7 AM
openclaw cron add \
  --schedule "0 7 * * *" \
  --tz "America/New_York" \
  --message "Generate my daily briefing"
```

Or manually:

```bash
# Morning (7 AM)
python3 scripts/daily_briefing.py --location Columbus --summary

# Evening (9 PM)
python3 scripts/daily_briefing.py --location Columbus --summary
```

## Output Format / Formato de Saída

### JSON Structure

```json
{
  "generated_at": "2026-02-11T07:00:00.000Z",
  "location": "Columbus",
  "date": "2026-02-11",
  "weekday": "Wednesday",
  "sections": [
    {
      "title": "🌅 Good Morning!",
      "content": "Start your day...",
      "type": "motivation"
    }
  ]
}
```

## Key Sections / Seções Principais

### 🌅 Morning Motivation / Motivação Matinal
Positive start to your day with focus and intention.

Começo positivo do seu dia com foco e intenção.

### 🎯 Today's Focus / Foco do Dia
Top 3 priorities with space for your own tasks.

Top 3 prioridades com espaço para suas tarefas.

### ✅ Daily Habits / Hábitos Diários
Track recurring daily goals for personal development.

Acompanhe metas recorrentes para desenvolvimento pessoal.

### 💚 Self-Care / Autocuidado
Reminders for hydration, breaks, and work-life balance.

Lembretes para hidratação, pausas e equilíbrio vida-trabalho.

### 🌙 Evening Reflection / Reflexão Noturna
Structured reflection questions for growth and gratitude.

Reflexão estruturada para crescimento e gratidão.

## Features / Funcionalidades

- ✅ Simple and fast / Simples e rápido
- 📝 Human-readable output / Saída legível para humanos
- 🎨 Emoji-enhanced sections / Seções com emojis
- 🌍 Location-aware / Consciente de localização
- 💾 JSON export for automation / Exportação JSON para automação
- 📅 Weekday-aware / Consciente do dia da semana

## How It Works / Como Funciona

1. **Date & Location:** Gets current date and your location / Obtém data atual e sua localização
2. **Section Generation:** Creates 5 key sections / Cria 5 seções principais
3. **Formatting:** Structures output for easy reading / Estrutura saída para leitura fácil
4. **Saving:** Exports to JSON for integrations / Exporta para JSON para integrações

## Use Cases / Casos de Uso

### Personal Productivity / Produtividade Pessoal

Start each morning with a structured briefing to set focus and priorities.

Comece cada manhã com um briefing estruturado para definir foco e prioridades.

### Personal Development / Desenvolvimento Pessoal

Use habit tracking and evening reflection to build self-awareness and growth.

Use rastreamento de hábitos e reflexão noturna para construir autoconsciência e crescimento.

### Remote Work / Trabalho Remoto

Maintain structure and self-care while working from home with briefings and breaks.

Mantenha estrutura e autocuidado enquanto trabalha de casa com briefings e pausas.

### Well-being / Bem-Estar

Stay mindful of self-care with regular hydration and break reminders.

Mantenha-se consciente do autocuidado com lembretes regulares de hidratação e pausas.

## Philosophy / Filosofia

This skill follows minimal productivity principles:
- Focus on what matters / Foque no que importa
- Simple over complex / Simples sobre complexo
- Consistency > intensity / Consistência > intensidade
- Progress, not perfection / Progresso, não perfeição

## Resources / Recursos

### scripts/daily_briefing.py
Main script that generates daily briefings with all sections.

Script principal que gera briefings diários com todas as seções.

### references/productivity.md
Tips and techniques for personal productivity and habit formation.

Dicas e técnicas para produtividade pessoal e formação de hábitos.

## Dependencies / Dependências

**None!** / **Nenhuma!**

Uses only Python standard library - no external dependencies required.

Usa apenas biblioteca padrão do Python - sem dependências externas necessárias.

## Tips / Dicas

### Morning Routine / Rotina Matinal

- Read your briefing while having coffee / Leia seu briefing enquanto toma café
- Fill in priorities the night before / Preencha prioridades na noite anterior
- Keep it simple - max 3 priorities / Mantenha simples - máx 3 prioridades

### Evening Routine / Rotina Noturna

- Spend 5 minutes on reflection / Gaste 5 minutos na reflexão
- Write down tomorrow's priority / Anote a prioridade de amanhã
- Practice gratitude daily / Pratique gratidão diariamente

### Building Habits / Construindo Hábitos

- Start with 1-2 habits / Comece com 1-2 hábitos
- Focus on consistency, not intensity / Foque na consistência, não na intensidade
- Track visually (use ☐/☑) / Acompanhe visualmente (use ☐/☑)

## Customization / Personalização

### Adding New Sections / Adicionando Novas Seções

Edit `scripts/daily_briefing.py` and add to the `generate_briefing()` function.

Edite `scripts/daily_briefing.py` e adicione à função `generate_briefing()`.

### Modifying Sections / Modificando Seções

Each section has: title, content, type. Customize as needed.

Cada seção tem: título, conteúdo, tipo. Personalize conforme necessário.

## License / Licença

MIT License - Use freely for personal and commercial purposes.
Licença MIT - Use livremente para fins pessoais e comerciais.

## Credits / Créditos

Created by **Gustavo (GustavoZiaugra)** with OpenClaw
Criado por **Gustavo (GustavoZiaugra)** com OpenClaw

- Simple productivity framework / Framework de produtividade simples
- Personal well-being focus / Foque em bem-estar pessoal
- Minimal and functional approach / Abordagem minimalista e funcional

---

**Find this and more OpenClaw skills at ClawHub.com**
**Encontre este e mais skills do OpenClaw em ClawHub.com**

⭐ **Star this repository if you find it useful!**
**⭐ Dê uma estrela neste repositório se você achar útil!**

📋 **Your personal assistant, just for you.**
📋 **Seu assistente pessoal, só para você.**

---

## 中文说明

# Personal Assistant（个人助手）

## 概述

生成个性化的每日简报，包含晨间激励、优先事项、习惯追踪和晚间反思。聚焦于生产力和身心健康，复杂度极低。

## 快速开始

```bash
# Generate daily briefing
python3 scripts/daily_briefing.py --location Columbus --summary

# Save to file
python3 scripts/daily_briefing.py --output daily_briefing.json
```

## 工作流程

### 晨间例程

用一份结构化的简报开始你的一天：

1. **激励：** 带着意图积极开始
2. **天气：** 查看当天的天气状况
3. **优先事项：** 设定最重要的 3 项任务
4. **习惯：** 追踪每日目标

### 一天之中

将简报作为你的参考：
- 查看优先事项清单
- 标记已完成的习惯
- 休息并保持充足水分

### 晚间回顾

用反思结束你的一天：
- 我完成了什么？
- 我对什么心怀感激？
- 我可以改进什么？
- 设定明天的优先事项

## 用法

### 生成简报

```bash
python3 scripts/daily_briefing.py --location Columbus --summary
```

输出：

```
📋 Daily Briefing - 2026-02-11 (Wednesday)

🌅 Good Morning!
Start your day with focus and intention.

🌡 Weather Check
Check the weather in Columbus before heading out.

🎯 Today's Focus
Top 3 priorities:
1. _____________________________
2. _____________________________
3. _____________________________

✅ Daily Habits
☐ Morning routine
☐ Hydration goals
☐ Learning time
☐ Evening review

💚 Self-Care
Remember to take breaks and stay hydrated.

🌙 Evening Review
1. What did I accomplish today?
2. What am I grateful for?
3. What could I have done better?
4. Tomorrow's top priority?
```

### 参数

| 参数 | 说明 | 默认值 |
|-----------|-------------|----------|
| `--location` | 你所在的城市 | `--location Miami` |
| `--output` | 输出文件 | `--output briefing.json` |
| `--summary` | 打印可读输出 | `--summary` |

## 每日自动化

使用 OpenClaw cron 设置晨间简报：

```bash
# Every day at 7 AM
openclaw cron add \
  --schedule "0 7 * * *" \
  --tz "America/New_York" \
  --message "Generate my daily briefing"
```

或手动运行：

```bash
# Morning (7 AM)
python3 scripts/daily_briefing.py --location Columbus --summary

# Evening (9 PM)
python3 scripts/daily_briefing.py --location Columbus --summary
```

## 输出格式

### JSON 结构

```json
{
  "generated_at": "2026-02-11T07:00:00.000Z",
  "location": "Columbus",
  "date": "2026-02-11",
  "weekday": "Wednesday",
  "sections": [
    {
      "title": "🌅 Good Morning!",
      "content": "Start your day...",
      "type": "motivation"
    }
  ]
}
```

## 关键板块

### 🌅 晨间激励
带着专注和意图积极开始你的一天。

### 🎯 今日焦点
最重要的 3 项优先事项，并留有填写你自己任务的空间。

### ✅ 每日习惯
追踪用于个人发展的反复出现的每日目标。

### 💚 自我照护
关于补水、休息和工作生活平衡的提醒。

### 🌙 晚间反思
用于成长与感恩的结构化反思问题。

## 功能特性

- ✅ 简单快速
- 📝 人类可读的输出
- 🎨 带 emoji 的板块
- 🌍 感知所在位置
- 💾 用于自动化的 JSON 导出
- 📅 感知星期几

## 工作原理

1. **日期与位置：** 获取当前日期和你所在的位置
2. **板块生成：** 创建 5 个关键板块
3. **格式化：** 将输出结构化以便于阅读
4. **保存：** 导出为 JSON 以供集成

## 使用场景

### 个人生产力

用一份结构化的简报开始每个清晨，以设定焦点和优先事项。

### 个人发展

利用习惯追踪和晚间反思来建立自我觉察与成长。

### 远程工作

在居家办公时，通过简报和休息来维持结构和自我照护。

### 身心健康

通过定期的补水和休息提醒，保持对自我照护的关注。

## 理念

此技能遵循极简生产力原则：
- 聚焦于真正重要的事
- 简单优于复杂
- 一致性 > 强度
- 进步，而非完美

## 资源

### scripts/daily_briefing.py
生成包含所有板块的每日简报的主脚本。

### references/productivity.md
关于个人生产力与习惯养成的技巧与方法。

## 依赖

**无！**

仅使用 Python 标准库 —— 无需任何外部依赖。

## 提示

### 晨间例程

- 喝咖啡时阅读你的简报
- 在前一晚填好优先事项
- 保持简单 —— 最多 3 项优先事项

### 晚间例程

- 花 5 分钟进行反思
- 写下明天的优先事项
- 每天练习感恩

### 养成习惯

- 从 1-2 个习惯开始
- 聚焦于一致性，而非强度
- 用视觉化方式追踪（使用 ☐/☑）

## 个性化定制

### 添加新板块

编辑 `scripts/daily_briefing.py` 并添加到 `generate_briefing()` 函数中。

### 修改板块

每个板块包含：标题、内容、类型。按需自定义。

## 许可证

MIT License - 可自由用于个人和商业用途。

## 致谢

由 **Gustavo (GustavoZiaugra)** 使用 OpenClaw 创建

- 简单的生产力框架
- 聚焦于个人身心健康
- 极简且实用的方法

---

**在 ClawHub.com 发现此技能及更多 OpenClaw 技能**

⭐ **如果你觉得有用，请为此仓库点星！**

📋 **你的个人助手，专为你打造。**
