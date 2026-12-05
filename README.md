# pairwise-window-focus-state

## 领域

应用开发

## 主题

多窗口激活与遮挡提示

## 说明

激活按系统焦点、提示按窗口标识、播放按失焦暂停。

## 目录

- `desktop/__init__.py`
- `desktop/winfocus.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_winfocus.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
