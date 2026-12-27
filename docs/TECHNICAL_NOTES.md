# Technical Notes / 技术说明

This historical prototype is preserved as written. The recorded FastAPI service version is 0.1.0 and prediction response schema is 1.0; neither is evidence of a published project release.

本历史原型保持原始实现。FastAPI 服务版本为 0.1.0，推理响应 schema 为 1.0，二者均不代表曾发布正式项目发行版。

## Evidence boundary / 证据边界

- Previous archival review statically inspected the 14 non-cache source/template files and retested task identification, default recommendation, six-file generation and syntax of generated Python. / 归档时静态审查 14 个有效文件，复测任务识别、默认推荐、六文件生成及 Python 语法。
- Historical development records support Windows deployment, FastAPI/Swagger, YOLO image inference, annotated images and JSON result listing. These runtime results were not reproduced during publication. / 历史记录支持 Windows 部署、FastAPI/Swagger、YOLO 图像推理、标注及 JSON 结果列表，本次未复跑。
- Direct JPEG and preview routes are present in source but were not independently retested. / 直接 JPEG 与预览接口为源码确认，未独立复测。
- Model weights, real inference outputs and historical build artefacts are not included. / 不含模型权重、真实推理输出及历史构建工件。

## Package generation / 部署包生成

The six files produced by the Jinja2 renderer and dependency resolver are:

`app.py`, `requirements.txt`, `deploy.sh`, `deploy.ps1`, `INSTALL.md`, `README.txt`.

The root-level `deploy.sh` is an earlier simplified historical script, not the generated package's deployment entry point.

根目录的 `deploy.sh` 是早期简化脚本，不等同于生成包的部署入口。

## Implemented API surface / 实际接口

| Method | Route | Function / 功能 |
| --- | --- | --- |
| GET | `/health` | Basic service status, not model readiness / 基础状态，不表示模型就绪 |
| GET | `/outputs` | List image artefacts / 工件列表 |
| GET | `/outputs/{filename}` | Retrieve an image artefact / 工件读取 |
| GET | `/results` | List persisted JSON records / JSON 结果列表 |
| POST | `/predict` | YOLO detections, optional annotation and JSON persistence / 检测、可选标注及结果保存 |
| POST | `/predict/image` | Annotated JPEG file / 标注文件 |
| POST | `/predict/preview` | Inline JPEG / 内联预览 |

The individual result URLs returned by the result-list endpoint do not have a corresponding retrieval route in the preserved snapshot. The OCR configuration generates deployment materials but its runtime returns a placeholder instead of performing OCR.

结果列表生成的单条结果 URL 未实现对应读取路由。OCR 支持配置及生成部署材料，但实际推理返回占位信息。

## Limitations / 已知限制

- Classification is keyword-based and defaults to image detection; recommendation is a fixed default lookup, not a trained recommender. / 任务识别采用关键词规则，默认回退图像检测，推荐采用固定默认配置。
- Dependency versions are not fully locked; there is no automatic CUDA compatibility optimisation. / 依赖未完整锁版，没有自动 CUDA 适配。
- Linux deployment was not independently runtime-verified. / Linux 部署未独立复测。
- The original deployment scripts bind to all interfaces, and the service lacks production-grade authentication, upload limits, retention policies and dedicated structured request logs. Do not run it on the public internet. / 原脚本绑定全部接口，缺少生产级认证、上传限制、保留策略及专用结构化请求日志，不应部署到公网。
- Reported latency can include first model loading and optional annotation; no verified model-only performance benchmark exists. / 延迟可能包含首次加载与标注，没有可核实的纯模型推理基准。
- Hardware/device recommendation, live cameras, a dedicated end-user UI, constraint-aware optimisation and hybrid agent orchestration are not implemented. / 硬件设备推荐、实时摄像头、专门用户界面、约束优化及混合智能体调度均未实现。

No new runtime testing or security certification took place during this publication. No maintenance or future releases are planned.

本次公开资料整理未进行新运行测试或安全认证，也不计划维护或发布后续版本。
