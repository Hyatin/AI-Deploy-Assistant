from dataclasses import dataclass
from ..knowledge_base.loader import load_task_library

@dataclass
class AIStack:
    task_id: str
    model: str
    framework: str
    deploy: str

def recommend_stack(task_id: str) -> AIStack:
    """
    根据 task_id 从知识库中读取默认配置，构建一个 AIStack。
    现在是“默认推荐”，以后可以在这里做多目标优化、硬件约束等。
    """
    tasks = load_task_library()

    if task_id not in tasks:
        # 如果知识库里没有这个任务，给一个兜底方案
        return AIStack(
            task_id=task_id,
            model="yolov8n",
            framework="pytorch",
            deploy="fastapi",
        )

    info = tasks[task_id]
    return AIStack(
        task_id=task_id,
        model=info.get("default_model", "yolov8n"),
        framework=info.get("default_framework", "pytorch"),
        deploy=info.get("default_deploy", "fastapi"),
    )
