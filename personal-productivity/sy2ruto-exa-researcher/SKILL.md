---
name: exa-researcher
description: |
  使用 Exa AI MCP 工具的综合研究能力。当您需要进行网络研究、收集公司信息、寻找人员、提取代码上下文或执行深入研究任务时使用。具体触发：网络搜索、公司研究、人员搜索、代码上下文提取、网络爬行和深度研究人员工作流程。非常适合市场研究、竞争分析、技术研究、新闻采集和任何知识密集型研究需求。
description_en: "Comprehensive research capabilities with Exa AI MCP tools. Use when you need to do web research, gather company information, find people, extract code context, or perform deep research tasks. Specific triggers: web search, company research, people search, code context extraction, web crawling, and deep researcher workflows. Ideal for market research, competitive analysis, technical research, news gathering, and any knowledge-intensive research need."
description_ar: "استخدم قدرات البحث الشاملة لأدوات Exa AI MCP. استخدمه عندما تحتاج إلى إجراء بحث على الويب، أو جمع معلومات عن الشركات، أو العثور على أشخاص، أو استخراج سياق الشيفرة، أو تنفيذ مهام بحث متعمق. شروط التفعيل المحددة: البحث على الويب، وبحث الشركات، والبحث عن الأشخاص، واستخراج سياق الشيفرة، والزحف على الويب، وسير عمل الباحث المتعمق. مثالي لأبحاث السوق، وتحليل المنافسين، والبحث التقني، وجمع الأخبار، وأي احتياجات بحث كثيفة المعرفة."
description_ms: "Gunakan keupayaan penyelidikan menyeluruh alat MCP Exa AI. Gunakan apabila anda perlu menjalankan penyelidikan web, mengumpul maklumat syarikat, mencari individu, mengekstrak konteks kod atau melaksanakan tugasan penyelidikan mendalam. Pencetus khusus: carian web, penyelidikan syarikat, carian individu, pengekstrakan konteks kod, merangkak web dan aliran kerja penyelidik penyelidikan mendalam Aliran Kerja. Sangat sesuai untuk penyelidikan pasaran, analisis persaingan, penyelidikan teknikal, pengumpulan berita dan sebarang keperluan penyelidikan intensif pengetahuan."
description_vi: "Sử dụng khả năng nghiên cứu toàn diện của công cụ Exa AI MCP. Dùng khi bạn cần nghiên cứu web, thu thập thông tin công ty, tìm người, trích xuất ngữ cảnh mã hoặc thực hiện tác vụ nghiên cứu chuyên sâu. Kích hoạt cụ thể: tìm kiếm web, nghiên cứu công ty, tìm kiếm người, trích xuất ngữ cảnh mã, thu thập dữ liệu web và quy trình nghiên cứu chuyên sâu Quy trình. Rất phù hợp cho nghiên cứu thị trường, phân tích cạnh tranh, nghiên cứu kỹ thuật, thu thập tin tức và mọi nhu cầu nghiên cứu chuyên sâu về kiến thức."

---

# Exa Researcher

## Overview

Exa Researcher provides powerful research capabilities through Exa AI's MCP tools, including web searches (basic and advanced), company and people research, code context extraction, web crawling, and deep research workflows.

## Core Capabilities

### 1. Web Search (Basic & Advanced)

**Basic Web Search** (`web_search_exa`)
- Quick web searches for general information
- Ideal for: factual queries, news, quick facts

**Advanced Web Search** (`web_search_advanced_exa`)
- More sophisticated search with filters and ranking
- Ideal for: detailed research, finding specific content types, narrowing results by freshness, region, etc.

### 2. Company Research (`company_research_exa`)
- Gather comprehensive information about companies
- Ideal for: competitive analysis, partner research, due diligence
- Use cases: company overview, financial data, recent news, leadership, products/services

### 3. People Search (`people_search_exa`)
- Find information about people by name or query
- Ideal for: background research, networking, finding experts
- Use cases: professional backgrounds, expertise areas, recent activity

### 4. Code Context (`get_code_context_exa`)
- Extract code context and technical information
- Ideal for: technical research, understanding codebases, finding code examples
- Use cases: understanding APIs, finding implementation patterns, technical documentation research

### 5. Web Crawling (`crawling_exa`)
- Systematic web crawling for comprehensive information gathering
- Ideal for: in-depth site research, content extraction, archiving
- Use cases: website analysis, content aggregation, research from specific domains

### 6. Deep Research (`deep_researcher_start`, `deep_researcher_check`)
- Long-running research workflows with progress tracking
- Ideal for: comprehensive multi-source research, trend analysis, information synthesis
- Use cases: research papers, market reports, feasibility studies, competitive intelligence

## Usage Guidelines

### When to Use Each Tool

| Task | Recommended Tool | Reason |
|------|------------------|--------|
| Quick facts, news | `web_search_exa` | Fast, simple queries |
| Detailed research with filters | `web_search_advanced_exa` | More control, better results |
| Company analysis | `company_research_exa` | Structured company data |
| Finding people/experts | `people_search_exa` | People-focused search |
| Technical/code research | `get_code_context_exa` | Code and API focused |
| Researching websites/domains | `crawling_exa` | Systematic site exploration |
| Long-term research projects | `deep_researcher_start` → `deep_researcher_check` | Multi-source, time-consuming |

### Research Workflow

1. **Identify the research goal** - What information do you need?
2. **Select the appropriate tool** - Match the task to the tool above
3. **Execute the search/research** - Call the Exa AI tool
4. **Analyze results** - Synthesize findings
5. **Iterate if needed** - Refine queries or use additional tools

## Advanced Use Cases

### Competitive Analysis
- Use `company_research_exa` for multiple competitors
- Combine with `web_search_advanced_exa` for recent news
- Document findings in structured format

### Market Research
- `web_search_advanced_exa` for market trends
- `crawling_exa` for industry reports and whitepapers
- Synthesize findings into market overview

### Technical Documentation Research
- `get_code_context_exa` for API documentation
- Find code examples and implementation patterns
- Extract technical specifications

### Background Research (People/Companies)
- `people_search_exa` for expertise matching
- `company_research_exa` for organizational context
- Combine for comprehensive profiles

### Long-Form Research Projects
- Use `deep_researcher_start` to initiate workflow
- Monitor progress with `deep_researcher_check`
- Let it run for complex, multi-source research needs

## Tips for Best Results

- **Be specific with queries** - More precise queries yield better results
- **Combine tools** - Multiple tools can provide comprehensive coverage
- **Use filters wisely** - Especially with advanced search (date ranges, regions, etc.)
- **Iterate** - Refine queries based on initial results
- **Store important findings** - Save significant research to memory
- **Consider search volume** - Complex searches may take longer