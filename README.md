# API 自动化测试项目 v0.1（B版）
## 设计要点
- **数据驱动**：用例数据与测试代码分离，加用例只改 JSON
- **三层断言**：状态码 → 响应体字段 → **数据库状态**
- **公共 fixture**：`conftest.py` 统一管理，自动注入
- **测试独立性**：唯一用户名（时间戳）、重复注册显式造前置数据
- **数据一致性**：`autocommit=True` 保证读到最新数据

## 运行
```bash
pip install fastapi uvicorn pymysql pytest requests pytest-html

uvicorn main:app --reload                       # 启动服务
pytest -v                                       # 跑全部测试
pytest --html=report.html --self-contained-html # 生成报告

