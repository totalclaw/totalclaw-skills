---
name: ai-ppt-generator
description: 使用百度 AI 生成 PPT。根据内容智能选择模板。
description_en: "Generate PPTs with Baidu AI. Intelligently selects templates based on content."
description_ar: "أنشئ عروض PPT باستخدام Baidu AI. اختر القوالب بذكاء بناءً على المحتوى."
description_ms: "Jana PPT menggunakan Baidu AI. Pilih templat secara pintar berdasarkan kandungan."
description_vi: "Tạo PPT bằng Baidu AI. Tự động chọn mẫu thông minh dựa trên nội dung."
metadata: { "openclaw": { "emoji": "📑", "requires": { "bins": ["python3"], "env":["BAIDU_API_KEY"]},"primaryEnv":"BAIDU_API_KEY" } }
---

# AI PPT Generator

Generate PPT using Baidu AI with intelligent template selection.

## Smart Workflow
1. **User provides PPT topic**
2. **Agent asks**: "Want to choose a template style?"
3. **If yes** → Show styles from `ppt_theme_list.py` → User picks → Use `generate_ppt.py` with chosen `tpl_id` and real `style_id`
4. **If no** → Use `random_ppt_theme.py` (auto-selects appropriate template based on topic content)

## Intelligent Template Selection
`random_ppt_theme.py` analyzes the topic and suggests appropriate template:
- **Business topics** → 企业商务 style
- **Technology topics** → 未来科技 style  
- **Education topics** → 卡通手绘 style
- **Creative topics** → 创意趣味 style
- **Cultural topics** → 中国风 or 文化艺术 style
- **Year-end reports** → 年终总结 style
- **Minimalist design** → 扁平简约 style
- **Artistic content** → 文艺清新 style

## Scripts
- `scripts/ppt_theme_list.py` - List all available templates with style_id and tpl_id
- `scripts/random_ppt_theme.py` - Smart template selection + generate PPT
- `scripts/generate_ppt.py` - Generate PPT with specific template (uses real style_id and tpl_id from API)

## Key Features
- **Smart categorization**: Analyzes topic content to suggest appropriate style
- **Fallback logic**: If template not found, automatically uses random selection
- **Complete parameters**: Properly passes both style_id and tpl_id to API

## Usage Examples
```bash
# List all templates with IDs
python3 scripts/ppt_theme_list.py

# Smart automatic selection (recommended for most users)
python3 scripts/random_ppt_theme.py --query "人工智能发展趋势报告"

# Specific template with proper style_id
python3 scripts/generate_ppt.py --query "儿童英语课件" --tpl_id 106

# Specific template with auto-suggested category
python3 scripts/random_ppt_theme.py --query "企业年度总结" --category "企业商务"
```

## Agent Steps
1. Get PPT topic from user
2. Ask: "Want to choose a template style?" 
3. **If user says YES**:
   - Run `ppt_theme_list.py` to show available templates
   - User selects a template (note the tpl_id)
   - Run `generate_ppt.py --query "TOPIC" --tpl_id ID`
4. **If user says NO**:
   - Run `random_ppt_theme.py --query "TOPIC"`
   - Script will auto-select appropriate template based on topic
5. Set timeout to 300 seconds (PPT generation takes 2-5 minutes)
6. Monitor output, wait for `is_end: true` to get final PPT URL

## Output Examples
**During generation:**
```json
{"status": "PPT生成中", "run_time": 45}
```

**Final result:**
```json
{
  "status": "PPT导出结束", 
  "is_end": true, 
  "data": {"ppt_url": "https://image0.bj.bcebos.com/...ppt"}
}
```

## Technical Notes
- **API integration**: Fetches real style_id from Baidu API for each template
- **Error handling**: If template not found, falls back to random selection
- **Timeout**: Generation takes 2-5 minutes, set sufficient timeout
- **Streaming**: Uses streaming API, wait for `is_end: true` before considering complete

---

## 中文说明

# AI PPT 生成器

使用百度 AI 生成 PPT，并智能选择模板。

## 智能工作流
1. **用户提供 PPT 主题**
2. **Agent 询问**："Want to choose a template style?"
3. **若选是** → 从 `ppt_theme_list.py` 展示样式 → 用户选择 → 使用 `generate_ppt.py`，传入所选的 `tpl_id` 和真实的 `style_id`
4. **若选否** → 使用 `random_ppt_theme.py`（根据主题内容自动选择合适的模板）

## 智能模板选择
`random_ppt_theme.py` 会分析主题并推荐合适的模板：
- **商务类主题** → 企业商务 样式
- **科技类主题** → 未来科技 样式  
- **教育类主题** → 卡通手绘 样式
- **创意类主题** → 创意趣味 样式
- **文化类主题** → 中国风 或 文化艺术 样式
- **年终报告** → 年终总结 样式
- **极简设计** → 扁平简约 样式
- **艺术类内容** → 文艺清新 样式

## 脚本
- `scripts/ppt_theme_list.py` - 列出所有可用模板及其 style_id 和 tpl_id
- `scripts/random_ppt_theme.py` - 智能模板选择 + 生成 PPT
- `scripts/generate_ppt.py` - 使用指定模板生成 PPT（使用来自 API 的真实 style_id 和 tpl_id）

## 主要特性
- **智能分类**：分析主题内容以推荐合适的样式
- **回退逻辑**：若未找到模板，则自动使用随机选择
- **完整参数**：正确地将 style_id 和 tpl_id 一并传递给 API

## 使用示例
```bash
# List all templates with IDs
python3 scripts/ppt_theme_list.py

# Smart automatic selection (recommended for most users)
python3 scripts/random_ppt_theme.py --query "人工智能发展趋势报告"

# Specific template with proper style_id
python3 scripts/generate_ppt.py --query "儿童英语课件" --tpl_id 106

# Specific template with auto-suggested category
python3 scripts/random_ppt_theme.py --query "企业年度总结" --category "企业商务"
```

## Agent 步骤
1. 从用户处获取 PPT 主题
2. 询问："Want to choose a template style?" 
3. **若用户回答 YES**：
   - 运行 `ppt_theme_list.py` 以展示可用模板
   - 用户选择一个模板（记下 tpl_id）
   - 运行 `generate_ppt.py --query "TOPIC" --tpl_id ID`
4. **若用户回答 NO**：
   - 运行 `random_ppt_theme.py --query "TOPIC"`
   - 脚本将根据主题自动选择合适的模板
5. 将超时设为 300 秒（PPT 生成需 2-5 分钟）
6. 监控输出，等待 `is_end: true` 以获取最终的 PPT URL

## 输出示例
**生成过程中：**
```json
{"status": "PPT生成中", "run_time": 45}
```

**最终结果：**
```json
{
  "status": "PPT导出结束", 
  "is_end": true, 
  "data": {"ppt_url": "https://image0.bj.bcebos.com/...ppt"}
}
```

## 技术说明
- **API 集成**：为每个模板从百度 API 获取真实的 style_id
- **错误处理**：若未找到模板，则回退到随机选择
- **超时**：生成需 2-5 分钟，请设置足够的超时时间
- **流式传输**：使用流式 API，在认为完成前请等待 `is_end: true`
