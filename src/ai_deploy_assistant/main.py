from .intent.nlu import infer_task_from_text
from .recommender.simple_recommender import recommend_stack
from .generator.template_renderer import render_deploy_package


def run_cli():
    print("=== AI Deploy Assistant (MVP) ===")
    user_text = input("请用一句话描述你想要的 AI 功能：\n> ")

    # 1. 需求理解：从人话 → task_id
    task_id = infer_task_from_text(user_text)
    print(f"[+] 推断任务类型: {task_id}")

    # 2. 推荐：从 task_id → AIStack(模型/框架/部署方式)
    stack = recommend_stack(task_id)
    print(
        f"[+] 推荐方案: model={stack.model}, framework={stack.framework}, deploy={stack.deploy}"
    )

    # 3. 生成部署包目录
    package_dir = render_deploy_package(
        task_id=stack.task_id,
        model=stack.model,
        framework=stack.framework,
    )
    print(f"[+] 已生成部署包目录: {package_dir.resolve()}")
    print("    包含: app.py, requirements.txt, deploy.sh (暂时简化版)")
    print("你可以进入该目录，安装依赖并启动 FastAPI 服务。")



if __name__ == "__main__":
    run_cli()
