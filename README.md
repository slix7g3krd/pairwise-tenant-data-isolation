# pairwise-tenant-data-isolation

## 领域

应用开发

## 主题

多租户数据隔离

## 说明

查询按租户、主键按组合、越权按拒绝。

## 目录

- `fullstack/__init__.py`
- `fullstack/tenant.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_tenant.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
