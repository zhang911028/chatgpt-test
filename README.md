# 公文待办处理流程（Python）

这是一个用于演示“公文待办处理流程”的 Python 脚本，支持：

- 步骤化流程配置；
- 多次单击（可配置单击次数）；
- 单击间隔时间设置；
- 步骤后等待时间设置；
- 表单数据填写模拟。

## 运行方式

```bash
python3 main.py
```

## 自定义流程

在 `main.py` 的 `build_default_workflow()` 中调整以下字段：

- `click_times`: 单击次数
- `click_interval_seconds`: 每次单击之间的间隔（秒）
- `wait_after_seconds`: 当前步骤结束后的等待时间（秒）
- `form_data`: 步骤中的表单内容
