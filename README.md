**# API 自动化测试项目

基于 FastAPI + MySQL 的用户接口测试项目：pytest + requests 做接口自动化，
YAML 数据驱动，Allure 出报告，GitHub Actions 做持续集成。
覆盖用户 注册 → 登录 → 查询 → 删除 全流程，并校验数据库一致性。

## 1. 项目背景与目标
- 被测对象：FastAPI + MySQL 用户服务（注册 / 登录 / 查询 / 删除 4 个接口）
- 目标：接口功能正确、异常参数有正确反馈、数据库状态与接口结果一致
- 原则：数据与代码分离（yaml）、加用例不改代码、结果可追溯（Allure + CI）

## 2. 被测接口
| 方法 | 路径 | 说明 |
|---|---|---|
| POST | /register | 注册。name 唯一、age 0–150；201 / 409 / 422 |
| POST | /login | 登录 |
| GET | /users/{user_id} | 查询；200 / 404 / 422 |
| DELETE | /users/{user_id} | 删除；204 / 404 |

## 3. 测试设计（20 条参数化用例）
| 模块 | 数 | 覆盖点 |
|---|---|---|
| 注册 | 6 | 正常(201)、重名(409)、缺字段/空 name/空 password/age 为负(422) |
| 登录 | 5 | 正常、密码错、用户不存在、参数缺失、空值 |
| 查询用户 | 4 | 存在(200)、不存在(404)、id 为 0(422)、id 为负(422) |
| 删除用户 | 2 | 删除存在(204，再查 404)、删除不存在(404) |
| 数据一致性 | 3 | 注册写库、重复注册不新增、非法注册不新增 |

设计要点：
- 数据驱动：用例在 data/*.yaml，加用例只改数据；
  conftest 的 pytest_generate_tests 按测试函数名自动加载。
- 统一入口：loaders.load_cases() 读文件，路径在 DATA_DIR。
- Allure 自动标记：pytest_collection_modifyitems 按文件名/用例名打
  feature / story / severity。
- 数据库校验：用例后回库核对记录，防"接口对但数据错"。

## 4. 项目结构
    main.py / db.py         FastAPI 服务 + MySQL 连接
    schema.sql              建表
    ci_init_db.py           CI 初始化数据库
    conftest.py             fixture + Allure 标记 + yaml 参数化钩子
    loaders.py              yaml 加载（DATA_DIR + load_cases）
    pytest.ini              配置
    requirements.txt        依赖
    data/*.yaml             测试数据（register / login / query）
    test_register.py        注册 6 条
    test_login.py           登录 5 条
    test_get_data.py        查询 4 条
    test_delete.py          删除 2 条
    test_db_consistency.py  数据一致性 3 条
    docs/                   测试计划/用例/执行记录/缺陷单/测试报告
    postman/                Postman 集合
    .github/workflows/ci.yml  CI 流水线

## 5. 缺陷记录（详见 docs/）
| 编号 | 问题 | 处理 |
|---|---|---|
| BUG-001 | 重复注册未返回 409 | 补重复注册用例 |
| BUG-002 | DELETE 路由/状态码不一致 | 统一 /users/{id}、204 |
| BUG-003 | get_user 缺 Path 校验 | user_id: int = Path(gt=0) |

## 6. 快速开始
1) pip install -r requirements.txt
2) mysql -h 127.0.0.1 -uroot -p8888 test_db < schema.sql
   （连接参数在 db.py 改）
3) uvicorn main:app --host 127.0.0.1 --port 8000
4) python -m pytest
5) allure serve allure-results  或打开 report.html

## 7. 持续集成（GitHub Actions）
每次 push / pull_request 执行 ci.yml：
MySQL 8 service（health check）→ 装依赖 → ci_init_db.py 建表 →
nohup 起 uvicorn，轮询 /docs 就绪 → pytest --alluredir →
上传 allure-results artifact → 失败时打印 uvicorn.log

## 8. 结果与后续
- 本地与 CI：20 passed
- 后续：业务链路串联用例、pytest-cov 覆盖率、Locust 压测、Docker 一键环境**