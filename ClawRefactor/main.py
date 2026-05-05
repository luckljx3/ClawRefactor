# main.py
import os
from dotenv import load_dotenv
from graph.workflow import ClawRefactorWorkflow

load_dotenv()

def main():
    print("🚀 ClawRefactor - OpenClaw 多 Agent 代码库智能化重构系统")
    print("=" * 60)
    
    # 项目路径（当前目录）
    repo_path = "."
    
    # 初始化工作流
    workflow = ClawRefactorWorkflow()
    
    print("✅ 多 Agent 系统初始化完成")
    print(f"📂 当前处理仓库: {os.path.abspath(repo_path)}\n")
    
    # 运行完整流程
    result = workflow.run(
        task="对整个代码库进行智能化重构，提升代码质量和可维护性",
        repo_path=repo_path
    )
    
    print("\n🎯 项目执行总结:")
    print(f"   • 处理状态: {result['status']}")
    print(f"   • 重构文件数: {result['files_processed']}")
    print(f"   • 审查得分: {result['review_score']}")
    print("\n✅ ClawRefactor 演示运行成功！可用于 GitHub 展示")

if __name__ == "__main__":
    main()