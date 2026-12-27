from __future__ import annotations

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class DependencyPlan:
    requirements: List[str]


def build_requirements(task_id: str, model: str, framework: str) -> DependencyPlan:
    """
    根据 task / model / framework 生成 requirements.txt 的内容（MVP规则版）。
    后续你可以把规则迁移到 knowledge YAML 中，或做更智能的依赖分解。
    """
    req: List[str] = []

    # 基础：部署服务一定要有
    req += [
        "fastapi>=0.110",
        "uvicorn[standard]>=0.23",
    ]

    # 通用：处理图片/上传等常见能力（工程上很常用）
    req += [
        "pydantic>=2.0",
        "python-multipart>=0.0.9",  # FastAPI 接收文件上传常用
        "pillow>=10.0",
    ]

    # 任务/框架相关
    fw = (framework or "").lower()
    m = (model or "").lower()

    if task_id == "image_detection":
        # YOLOv8 工程落地：ultralytics + opencv 是最常见组合
        # 注意：ultralytics 依赖 torch；torch 的 CUDA 版本在不同机器上差异很大
        # MVP 先写 torch，让用户按需替换成官方 CUDA 指令安装版本（后面可生成提示文档）
        req += [
            "ultralytics>=8.0.0",
            "opencv-python>=4.8.0",
        ]
        if "torch" not in req:
            req += ["torch"]

    if task_id == "ocr":
        # PaddleOCR 典型依赖组合
        req += [
            "paddleocr>=2.7.0",
            "opencv-python>=4.8.0",
        ]
        # paddlepaddle 在不同平台有 CPU/GPU 包差异；先写通用名
        if "paddlepaddle" not in req:
            req += ["paddlepaddle"]

    # 如果明确框架，做兜底补强（避免 task_id 没匹配时依赖为空）
    if fw == "pytorch" and "torch" not in req:
        req += ["torch"]
    if fw in {"paddle", "paddlepaddle"} and "paddlepaddle" not in req:
        req += ["paddlepaddle"]

    # 去重并保持顺序
    deduped: List[str] = []
    seen = set()
    for r in req:
        if r not in seen:
            deduped.append(r)
            seen.add(r)

    return DependencyPlan(requirements=deduped)
