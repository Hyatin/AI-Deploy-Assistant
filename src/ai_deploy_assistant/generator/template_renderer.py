from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from .dependency_resolver import build_requirements


def _get_project_root() -> Path:
    # 当前文件: src/ai_deploy_assistant/generator/template_renderer.py
    # parents[0] = generator
    # parents[1] = ai_deploy_assistant
    # parents[2] = src
    # parents[3] = 项目根目录
    return Path(__file__).resolve().parents[3]


def render_deploy_package(
    task_id: str,
    model: str,
    framework: str,
) -> Path:
    """
    生成一个部署包目录，比如:
      build/image_detection_yolov8n/
        - deploy.sh
        - app.py
        - requirements.txt
    返回生成目录的 Path。
    """
    project_root = _get_project_root()
    templates_dir = project_root / "templates"

    env = Environment(loader=FileSystemLoader(str(templates_dir)))

    # 1) 确定输出目录
    build_dir = project_root / "build"
    package_dir_name = f"{task_id}_{model}"
    package_dir = build_dir / package_dir_name
    package_dir.mkdir(parents=True, exist_ok=True)

    # 2) 渲染 deploy.sh
    deploy_tpl = env.get_template("deploy.sh.j2")
    deploy_content = deploy_tpl.render(model=model, framework=framework)
    deploy_path = package_dir / "deploy.sh"
    deploy_path.write_text(deploy_content, encoding="utf-8")
    try:
        deploy_path.chmod(0o755)
    except Exception:
        pass
    # 2.5) 渲染 deploy.ps1 (Windows PowerShell)
    ps1_tpl = env.get_template("deploy.ps1.j2")
    ps1_content = ps1_tpl.render(model=model, framework=framework)
    ps1_path = package_dir / "deploy.ps1"
    ps1_path.write_text(ps1_content, encoding="utf-8")


    # 3) 渲染 app.py (FastAPI)
    app_tpl = env.get_template("app_fastapi.py.j2")
    app_content = app_tpl.render(task_id=task_id, model=model)
    app_path = package_dir / "app.py"
    app_path.write_text(app_content, encoding="utf-8")

    # 3.5) 渲染 INSTALL.md（外行一站式说明）
    install_tpl = env.get_template("INSTALL.md.j2")
    install_content = install_tpl.render(task_id=task_id, model=model, framework=framework)
    install_path = package_dir / "INSTALL.md"
    install_path.write_text(install_content, encoding="utf-8")
    # (新增) 渲染 README.txt（外行入口提示）
    readme_tpl = env.get_template("README.txt.j2")
    readme_content = readme_tpl.render(task_id=task_id, model=model, framework=framework)
    (package_dir / "README.txt").write_text(readme_content, encoding="utf-8")

    # 4) 生成 requirements.txt（根据 task/model/framework 自动补全）
    plan = build_requirements(task_id=task_id, model=model, framework=framework)
    req_path = package_dir / "requirements.txt"
    req_path.write_text("\n".join(plan.requirements) + "\n", encoding="utf-8")


    return package_dir
