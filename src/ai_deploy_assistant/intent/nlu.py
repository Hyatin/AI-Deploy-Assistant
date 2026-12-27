from typing import Literal

TaskId = Literal["image_detection", "ocr"]

def infer_task_from_text(text: str) -> TaskId:
    t = text.lower()
    if any(k in t for k in ["camera", "monitor", "detect", "object", "货物", "监控"]):
        return "image_detection"
    if any(k in t for k in ["text", "ocr", "invoice", "票据", "文字"]):
        return "ocr"
    # 默认回退：先用图像检测
    return "image_detection"
