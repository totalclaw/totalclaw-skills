---
name: ctf-writeup-generator
description: 通过标记检测、挑战分类和正确的降价格式解决会话，自动生成专业的 CTF 文章
description_en: "Automatically generate professional CTF articles with mark detection, challenge classification and correct markdown format resolution Session"
description_ar: "إنشاء مقالات CTF احترافية تلقائيًا من جلسات الحل مع اكتشاف العلامات وتصنيف التحديات وتنسيق Markdown الصحيح"
description_ms: "Selesaikan Sesi melalui pengesanan tanda, pengelasan cabaran dan pemformatan penurunan harga yang betul, menjana artikel CTF profesional secara automatik"
description_vi: "Tự động tạo bài viết CTF chuyên nghiệp bằng cách giải Phiên thông qua phát hiện cờ, phân loại thử thách và định dạng Markdown chính xác"
tags:
  - cybersecurity
  - ctf
  - documentation
  - pentesting
  - writeups
homepage: https://github.com/yourusername/ctf-writeup-generator
---

# CTF Writeup Generator

## Description

This skill helps CTF players, security researchers, and cybersecurity educators automatically generate professional writeups from their solving sessions. It intelligently detects flag formats, categorizes challenges, structures the writeup with proper headings, and includes code blocks with syntax highlighting.

Perfect for:
- Creating platform-specific writeups (HackTheBox, TryHackMe, OffSec, etc.)
- Documenting Jeopardy-style CTF solutions
- Generating educational content for training materials
- Building a portfolio of security research

## When to Use

Use this skill when the user:
- Says "generate a CTF writeup"
- Mentions "document my CTF solution"
- Asks to "create a writeup for [challenge name]"
- References completing a CTF challenge and needs documentation
- Wants to format their solving process professionally
- Needs to extract and format flags from their notes

## Features

### Flag Format Detection
Automatically detects and validates common CTF flag formats:
- `CTF{...}`, `FLAG{...}`, `flag{...}`
- Platform-specific: `HTB{...}`, `THM{...}`, `SHAASTRA{...}`, `picoCTF{...}`
- Custom regex patterns for competition-specific formats
- Case-sensitive validation support

### Challenge Categories
Automatically categorizes based on keywords and tools used:
- **Web Exploitation**: SQL injection, XSS, CSRF, authentication bypass
- **Binary Exploitation**: Buffer overflow, ROP, format strings, heap exploitation
- **Reverse Engineering**: Binary analysis, decompilation, obfuscation
- **Cryptography**: Classical ciphers, modern crypto, hash cracking
- **Forensics**: Steganography, memory forensics, network analysis, disk imaging
- **OSINT**: Information gathering, social media analysis
- **PWN**: Exploitation, shellcode, privilege escalation
- **Miscellaneous**: Mixed or unique challenge types

### Structured Output
Generates properly formatted markdown writeups with:
- Challenge metadata (name, category, difficulty, points)
- Executive summary
- Reconnaissance findings
- Step-by-step solution with code blocks
- Tools used section
- Flag submission
- Key learnings and takeaways
- Optional: Additional resources and references

### Code Formatting
Proper syntax highlighting for:
- Python, Bash, JavaScript, C/C++
- Assembly (x86, ARM)
- SQL queries
- Command-line tools output
- Network packet analysis

## Instructions

When a user requests a CTF writeup, follow this workflow:

1. **Gather Information**
   Ask the user for:
   - Challenge name
   - Platform/CTF name (e.g., "HackTheBox", "Shaastra CTF")
   - Category (or detect from description)
   - Difficulty level (Easy/Medium/Hard or points value)
   - Flag format if non-standard
   - Their solving process/notes

2. **Process the Content**
   - Extract technical steps from their description
   - Identify tools and commands used
   - Detect flag format and validate
   - Categorize the challenge
   - Structure the flow logically

3. **Generate the Writeup**
   Create a markdown document with this structure:

   ```markdown
   # [Challenge Name] - [Platform] CTF Writeup
   
   **Author**: [Author name or handle]  
   **Date**: [Current date]  
   **Category**: [Category]  
   **Difficulty**: [Difficulty]  
   **Points**: [Points if applicable]
   
   ## Summary
   
   [2-3 sentence overview of the challenge and solution approach]
   
   ## Challenge Description
   
   [Original challenge description if provided]
   
   ## Reconnaissance
   
   [Initial enumeration and information gathering]
   
   ## Solution
   
   ### Step 1: [Phase name]
   
   [Detailed explanation with commands/code]
   
   ```bash
   # Commands used
   ```
   
   ### Step 2: [Next phase]
   
   [Continue with logical progression]
   
   ## Tools Used
   
   - Tool 1: Purpose
   - Tool 2: Purpose
   
   ## Flag
   
   ```
   FLAG{...}
   ```
   
   ## Key Takeaways
   
   - Learning point 1
   - Learning point 2
   
   ## References
   
   - [Relevant links]
   ```

4. **Validate and Enhance**
   - Check flag format matches the platform
   - Ensure code blocks have proper syntax highlighting
   - Add explanatory comments to complex commands
   - Include alternative approaches if mentioned

5. **Save the Writeup**
   Save the generated writeup to a markdown file named:
   `[platform]_[challenge-name]_writeup.md`

## Example Usage

**User**: "I just solved the 'Binary Bash' challenge from Shaastra CTF. It was a buffer overflow where I had to overwrite the return address. The flag was Shaastra{buff3r_0v3rfl0w_m4st3r}. Can you generate a writeup?"

**Agent Response**:
1. Asks for additional details (tools used, exact exploit steps)
2. Generates a professional writeup with:
   - Proper challenge metadata
   - Binary exploitation category
   - Step-by-step buffer overflow explanation
   - Code blocks with assembly/C code
   - GDB commands used
   - Flag in correct format
   - Learning points about memory safety

## Platform-Specific Templates

### HackTheBox
- Include machine IP, OS, and difficulty rating
- Add user/root flag sections
- Include attack path diagram if complex

### OffSec/OSCP
- Focus on enumeration methodology
- Document privilege escalation chains
- Include proof screenshots references

### Jeopardy CTF
- List point values and solve times
- Include team strategy if relevant
- Categorize by challenge type

## Advanced Features

### Multi-Tool Integration
- Reference other skills for specific tasks:
  - `ghidra-skill` for reverse engineering analysis
  - `burpsuite-skill` for web exploitation
  - `volatility-skill` for memory forensics

### Writeup Templates
Support for different writeup styles:
- **Academic**: Detailed with theoretical background
- **Speedrun**: Concise with just essential steps
- **Tutorial**: Beginner-friendly with extra explanations
- **Portfolio**: Professional format for job applications

### Export Formats
- Standard Markdown (.md)
- PDF via pandoc
- HTML with custom CSS
- Platform-specific formats (HTB Academy, Medium, dev.to)

## Security Considerations

- Never include actual credentials or sensitive API keys
- Sanitize paths that might reveal system information
- Respect competition rules (don't publish during active CTF)
- Add spoiler warnings for recent challenges
- Verify flag sharing is allowed by platform

## Configuration

Users can customize via environment variables:

```bash
# Set default author name
export CTF_AUTHOR="akm626"

# Set default CTF platform
export CTF_PLATFORM="HackTheBox"

# Set preferred writeup style
export CTF_WRITEUP_STYLE="tutorial"

# Enable automatic screenshot embedding
export CTF_AUTO_SCREENSHOTS=true
```

## Dependencies

- Basic markdown processor (built-in)
- Optional: pandoc (for PDF export)
- Optional: pygments (for enhanced syntax highlighting)

## Tips for Best Results

1. Provide detailed solving notes - the more context, the better
2. Include command outputs when relevant
3. Mention dead-ends and why they failed (valuable learning)
4. Reference CVEs and tool documentation
5. Add your unique insights and methodology
6. Keep flag formats consistent with the platform

## Example Writeup Structure

For a web exploitation challenge:

```markdown
# SQL Injection Master - Shaastra CTF 2026

**Author**: akm626  
**Date**: February 08, 2026  
**Category**: Web Exploitation  
**Difficulty**: Medium  
**Points**: 300

## Summary

This challenge involved exploiting a SQL injection vulnerability in a login form to extract database contents and retrieve the flag. The application used client-side filtering which was easily bypassed.

## Challenge Description

[Original description...]

## Reconnaissance

Initial enumeration revealed a PHP-based login portal running on Apache. Basic directory fuzzing found:

```bash
ffuf -w common.txt -u http://target.com/FUZZ

admin/
backup/
config/
```

## Solution

### Step 1: Identifying the Injection Point

Testing the login form with basic SQL injection payloads:

```sql
' OR '1'='1' --
admin' --
' UNION SELECT NULL--
```

### Step 2: Database Enumeration

Used SQLMap to automate extraction:

```bash
sqlmap -u "http://target.com/login.php" --data="username=admin&password=test" \
       --technique=U --dump --batch
```

[Continue with detailed steps...]

## Flag

```
SHAASTRA{sql_inj3ct10n_pr0}
```

## Key Takeaways

- Always test for SQL injection on input fields
- Client-side validation is not security
- Parameterized queries prevent SQL injection

## Tools Used

- **Burp Suite**: Request interception
- **SQLMap**: Automated SQL injection
- **ffuf**: Directory fuzzing

## References

- [OWASP SQL Injection Guide](https://owasp.org/...)
- [SQLMap Documentation](https://sqlmap.org/)
```

## Contributing

Users can improve this skill by:
- Adding new flag format patterns
- Contributing platform-specific templates
- Enhancing categorization logic
- Sharing example writeups

## License

MIT License - Free to use and modify

## Support

For issues or suggestions, contact the skill maintainer or file an issue on the GitHub repository.

---

## 中文说明

# CTF Writeup Generator

## 描述

本技能帮助 CTF 选手、安全研究人员和网络安全教育者从他们的解题过程中自动生成专业的 writeup。它能智能检测 flag 格式、对挑战进行分类、用恰当的标题结构化 writeup，并包含带语法高亮的代码块。

非常适合：
- 创建特定平台的 writeup（HackTheBox、TryHackMe、OffSec 等）
- 记录 Jeopardy 风格 CTF 的解题方案
- 为培训材料生成教学内容
- 构建安全研究作品集

## 何时使用

当用户出现以下情况时使用本技能：
- 说"生成一篇 CTF writeup"
- 提到"记录我的 CTF 解题方案"
- 要求"为 [挑战名称] 创建一篇 writeup"
- 提及完成了某个 CTF 挑战并需要文档
- 想要专业地格式化其解题过程
- 需要从笔记中提取并格式化 flag

## 功能

### Flag 格式检测
自动检测并校验常见的 CTF flag 格式：
- `CTF{...}`、`FLAG{...}`、`flag{...}`
- 特定平台：`HTB{...}`、`THM{...}`、`SHAASTRA{...}`、`picoCTF{...}`
- 针对特定赛事格式的自定义正则表达式
- 支持大小写敏感校验

### 挑战类别
根据关键词和所用工具自动分类：
- **Web Exploitation**：SQL 注入、XSS、CSRF、认证绕过
- **Binary Exploitation**：缓冲区溢出、ROP、格式化字符串、堆利用
- **Reverse Engineering**：二进制分析、反编译、混淆
- **Cryptography**：古典密码、现代密码学、哈希破解
- **Forensics**：隐写术、内存取证、网络分析、磁盘镜像
- **OSINT**：信息搜集、社交媒体分析
- **PWN**：漏洞利用、shellcode、权限提升
- **Miscellaneous**：混合或独特的挑战类型

### 结构化输出
生成格式正确的 markdown writeup，包含：
- 挑战元数据（名称、类别、难度、分值）
- 执行摘要
- 侦察发现
- 带代码块的分步解题方案
- 所用工具部分
- Flag 提交
- 关键收获与心得
- 可选：补充资源与参考资料

### 代码格式化
为以下内容提供正确的语法高亮：
- Python、Bash、JavaScript、C/C++
- 汇编（x86、ARM）
- SQL 查询
- 命令行工具输出
- 网络数据包分析

## 操作说明

当用户请求一篇 CTF writeup 时，遵循以下工作流程：

1. **搜集信息**
   向用户询问：
   - 挑战名称
   - 平台/CTF 名称（例如 "HackTheBox"、"Shaastra CTF"）
   - 类别（或从描述中检测）
   - 难度等级（Easy/Medium/Hard 或分值）
   - 非标准 flag 格式
   - 他们的解题过程/笔记

2. **处理内容**
   - 从描述中提取技术步骤
   - 识别所用工具和命令
   - 检测并校验 flag 格式
   - 对挑战进行分类
   - 逻辑化地组织流程

3. **生成 Writeup**
   创建具有如下结构的 markdown 文档：

   ```markdown
   # [Challenge Name] - [Platform] CTF Writeup
   
   **Author**: [Author name or handle]  
   **Date**: [Current date]  
   **Category**: [Category]  
   **Difficulty**: [Difficulty]  
   **Points**: [Points if applicable]
   
   ## Summary
   
   [2-3 sentence overview of the challenge and solution approach]
   
   ## Challenge Description
   
   [Original challenge description if provided]
   
   ## Reconnaissance
   
   [Initial enumeration and information gathering]
   
   ## Solution
   
   ### Step 1: [Phase name]
   
   [Detailed explanation with commands/code]
   
   ```bash
   # Commands used
   ```
   
   ### Step 2: [Next phase]
   
   [Continue with logical progression]
   
   ## Tools Used
   
   - Tool 1: Purpose
   - Tool 2: Purpose
   
   ## Flag
   
   ```
   FLAG{...}
   ```
   
   ## Key Takeaways
   
   - Learning point 1
   - Learning point 2
   
   ## References
   
   - [Relevant links]
   ```

4. **校验与增强**
   - 检查 flag 格式是否与平台匹配
   - 确保代码块具有正确的语法高亮
   - 为复杂命令添加解释性注释
   - 如有提及，包含替代方案

5. **保存 Writeup**
   将生成的 writeup 保存为命名如下的 markdown 文件：
   `[platform]_[challenge-name]_writeup.md`

## 使用示例

**用户**："我刚解出了 Shaastra CTF 的 'Binary Bash' 挑战。这是一个缓冲区溢出，我需要覆盖返回地址。flag 是 Shaastra{buff3r_0v3rfl0w_m4st3r}。你能生成一篇 writeup 吗？"

**Agent 响应**：
1. 询问补充细节（所用工具、确切的利用步骤）
2. 生成一篇专业的 writeup，包含：
   - 正确的挑战元数据
   - Binary exploitation 类别
   - 分步的缓冲区溢出讲解
   - 带汇编/C 代码的代码块
   - 所用的 GDB 命令
   - 正确格式的 flag
   - 关于内存安全的学习要点

## 特定平台模板

### HackTheBox
- 包含机器 IP、操作系统和难度评级
- 添加 user/root flag 部分
- 如较复杂，包含攻击路径图

### OffSec/OSCP
- 聚焦枚举方法论
- 记录权限提升链
- 包含证明截图引用

### Jeopardy CTF
- 列出分值和解题时间
- 如相关，包含团队策略
- 按挑战类型分类

## 高级功能

### 多工具集成
- 引用其他技能完成特定任务：
  - `ghidra-skill` 用于逆向工程分析
  - `burpsuite-skill` 用于 Web 漏洞利用
  - `volatility-skill` 用于内存取证

### Writeup 模板
支持不同的 writeup 风格：
- **Academic**：详尽且带理论背景
- **Speedrun**：简洁，仅含核心步骤
- **Tutorial**：对新手友好，附加额外讲解
- **Portfolio**：用于求职申请的专业格式

### 导出格式
- 标准 Markdown（.md）
- 通过 pandoc 导出 PDF
- 带自定义 CSS 的 HTML
- 特定平台格式（HTB Academy、Medium、dev.to）

## 安全注意事项

- 切勿包含真实凭据或敏感 API 密钥
- 清理可能泄露系统信息的路径
- 遵守赛事规则（不在 CTF 进行期间发布）
- 为近期挑战添加剧透警告
- 确认平台允许分享 flag

## 配置

用户可通过环境变量自定义：

```bash
# Set default author name
export CTF_AUTHOR="akm626"

# Set default CTF platform
export CTF_PLATFORM="HackTheBox"

# Set preferred writeup style
export CTF_WRITEUP_STYLE="tutorial"

# Enable automatic screenshot embedding
export CTF_AUTO_SCREENSHOTS=true
```

## 依赖

- 基础 markdown 处理器（内置）
- 可选：pandoc（用于 PDF 导出）
- 可选：pygments（用于增强语法高亮）

## 获得最佳结果的技巧

1. 提供详细的解题笔记——上下文越多越好
2. 相关时包含命令输出
3. 提及走过的弯路及失败原因（宝贵的学习内容）
4. 引用 CVE 和工具文档
5. 加入你独特的见解和方法论
6. 保持 flag 格式与平台一致

## Writeup 结构示例

对于一个 web exploitation 挑战：

```markdown
# SQL Injection Master - Shaastra CTF 2026

**Author**: akm626  
**Date**: February 08, 2026  
**Category**: Web Exploitation  
**Difficulty**: Medium  
**Points**: 300

## Summary

This challenge involved exploiting a SQL injection vulnerability in a login form to extract database contents and retrieve the flag. The application used client-side filtering which was easily bypassed.

## Challenge Description

[Original description...]

## Reconnaissance

Initial enumeration revealed a PHP-based login portal running on Apache. Basic directory fuzzing found:

```bash
ffuf -w common.txt -u http://target.com/FUZZ

admin/
backup/
config/
```

## Solution

### Step 1: Identifying the Injection Point

Testing the login form with basic SQL injection payloads:

```sql
' OR '1'='1' --
admin' --
' UNION SELECT NULL--
```

### Step 2: Database Enumeration

Used SQLMap to automate extraction:

```bash
sqlmap -u "http://target.com/login.php" --data="username=admin&password=test" \
       --technique=U --dump --batch
```

[Continue with detailed steps...]

## Flag

```
SHAASTRA{sql_inj3ct10n_pr0}
```

## Key Takeaways

- Always test for SQL injection on input fields
- Client-side validation is not security
- Parameterized queries prevent SQL injection

## Tools Used

- **Burp Suite**: Request interception
- **SQLMap**: Automated SQL injection
- **ffuf**: Directory fuzzing

## References

- [OWASP SQL Injection Guide](https://owasp.org/...)
- [SQLMap Documentation](https://sqlmap.org/)
```

## 贡献

用户可通过以下方式改进本技能：
- 添加新的 flag 格式模式
- 贡献特定平台模板
- 增强分类逻辑
- 分享 writeup 示例

## 许可证

MIT License - 可自由使用和修改

## 支持

如有问题或建议，请联系技能维护者或在 GitHub 仓库提交 issue。
