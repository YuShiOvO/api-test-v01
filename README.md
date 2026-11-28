# API 自动化测试项目 v0.1

基于 FastAPI + MySQL + pytest 的接口自动化测试项目。

## 技术栈
- 被测服务：FastAPI + MySQL 8.0
- 测试框架：pytest + requests
- 数据驱动：JSON 用例文件

## 接口
| 方法 | 路径 | 说明 |
|---|---|---|
| POST | /register | 用户注册（密码 sha256 哈希存储）|
| POST | /login | 用户登录（返回 token 占位）|
| GET | /users/{id} | 查询用户（不含 password）|

## 测试用例（14 条）
- 注册 4 条：正常 / 重复 / 非法参数 / 缺字段
- 登录 4 条：正常 / 密码错 / 用户不存在 / 缺字段
- 查询 5 条：存在 / 不存在 / 非数字 / 0 / 负数

## 运行
```bash
pip install fastapi uvicorn pymysql pytest requests
uvicorn main:app --reload          # 启动服务

pytest -v                          # 跑测试
pytest --html=report.html --self-contained-html   # 生成报告
