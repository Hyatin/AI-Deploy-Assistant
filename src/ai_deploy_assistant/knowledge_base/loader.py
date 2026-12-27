from pathlib import Path
from typing import Any, Dict

import yaml


def load_task_library() -> Dict[str, Any]:
    """
    加载 knowledge/task_library.yaml，返回一个 dict。
    """
    # 当前文件：src/ai_deploy_assistant/knowledge_base/loader.py
    project_root = Path(__file__).resolve().parents[3]
    yaml_path = project_root / "knowledge" / "task_library.yaml"

    with yaml_path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    # 期望结构：{"tasks": {task_id: {...}, ...}}
    return data.get("tasks", {})
