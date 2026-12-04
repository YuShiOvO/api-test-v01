# API 自动化测试项目 v0.1
## 设计要点
- **数据驱动**：用例数据与测试代码分离，加用例只改 JSON
- **三层断言**：状态码 → 响应体字段 → **数据库状态**
- **公共 fixture**：`conftest.py` 统一管理，自动注入
- **测试独立性**：唯一用户名（时间戳）、重复注册显式造前置数据
- **数据一致性**：`autocommit=True` 保证读到最新数据
## 项目文档
| 文档 | 路径 |
|---|---|
| 测试计划 | docs/01-测试计划.md |
| 用例清单 | docs/02-测试用例清单.md |
| 执行记录 | docs/03-测试执行记录.md |
| 缺陷报告 | docs/04-缺陷报告.md |
| 测试报告 | docs/05-测试报告.md |

## 测试报告
- pytest-html：`report.html`（本地生成）
- Allure：`allure-report/`（`allure generate` 生成）
## 运行
```bash
pip install fastapi uvicorn pymysql pytest requests pytest-html

uvicorn main:app --reload                       # 启动服务
pytest -v                                       # 跑全部测试
pytest --html=report.html --self-contained-html # 生成报告



