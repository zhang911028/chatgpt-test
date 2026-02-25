"""公文待办处理流程示例。

功能点：
1. 通过步骤列表驱动流程（登录、签收、拟办、提交等）。
2. 支持“多次单击”动作，并可设置每次单击间隔。
3. 支持步骤级等待时间，模拟系统处理耗时。

说明：
- 该示例使用打印来模拟页面点击与表单处理。
- 如需接入真实系统，可将 `_click`、`_fill_form` 替换为 Selenium/Playwright 实现。
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class StepAction:
    """定义公文处理单个步骤。"""

    name: str
    target: str
    click_times: int = 1
    click_interval_seconds: float = 0.2
    wait_after_seconds: float = 0.0
    form_data: Dict[str, str] = field(default_factory=dict)
    comment: Optional[str] = None


class DocumentTodoProcessor:
    """公文待办处理流程执行器。"""

    def __init__(self, steps: List[StepAction]):
        self.steps = steps

    def run(self) -> None:
        print("开始执行公文待办处理流程...\n")
        for index, step in enumerate(self.steps, start=1):
            self._execute_step(index, step)
        print("\n流程执行完成。")

    def _execute_step(self, index: int, step: StepAction) -> None:
        print(f"[{index}] 步骤：{step.name}")
        if step.comment:
            print(f"    说明：{step.comment}")

        self._multi_click(
            target=step.target,
            times=step.click_times,
            interval_seconds=step.click_interval_seconds,
        )

        if step.form_data:
            self._fill_form(step.form_data)

        if step.wait_after_seconds > 0:
            print(f"    等待系统处理 {step.wait_after_seconds:.1f}s...")
            time.sleep(step.wait_after_seconds)

    def _multi_click(self, target: str, times: int, interval_seconds: float) -> None:
        for i in range(1, times + 1):
            self._click(target, i, times)
            if i < times:
                print(f"    间隔等待 {interval_seconds:.1f}s")
                time.sleep(interval_seconds)

    @staticmethod
    def _click(target: str, current: int, total: int) -> None:
        print(f"    单击目标：{target} ({current}/{total})")

    @staticmethod
    def _fill_form(form_data: Dict[str, str]) -> None:
        print("    填写表单：")
        for key, value in form_data.items():
            print(f"      - {key}: {value}")


def build_default_workflow() -> List[StepAction]:
    """构建一个默认公文待办处理流程。"""

    return [
        StepAction(
            name="进入待办列表",
            target="菜单-公文待办",
            click_times=2,
            click_interval_seconds=0.3,
            wait_after_seconds=0.5,
        ),
        StepAction(
            name="打开待办公文",
            target="第一条待办",
            click_times=2,
            click_interval_seconds=0.2,
            wait_after_seconds=0.8,
            comment="双击打开详情页",
        ),
        StepAction(
            name="填写处理意见",
            target="拟办意见输入框",
            click_times=1,
            form_data={
                "处理意见": "请办公室复核后按流程办理。",
                "办理时限": "今日下班前",
            },
            wait_after_seconds=0.2,
        ),
        StepAction(
            name="提交并确认",
            target="提交按钮",
            click_times=3,
            click_interval_seconds=0.5,
            wait_after_seconds=1.0,
            comment="多次单击用于防止页面卡顿导致提交失败",
        ),
    ]


if __name__ == "__main__":
    workflow = build_default_workflow()
    processor = DocumentTodoProcessor(workflow)
    processor.run()
