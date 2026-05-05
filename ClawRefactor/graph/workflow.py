# graph/workflow.py
import os
from typing import Dict, List
from agents.orchestrator import OrchestratorAgent
from agents.analyzer import AnalyzerAgent
from agents.refactor import RefactorAgent
from agents.reviewer import ReviewerAgent
from agents.tester import TesterAgent

class ClawRefactorWorkflow:
    def __init__(self):
        self.orchestrator = OrchestratorAgent()
        self.analyzer = AnalyzerAgent()
        self.refactor = RefactorAgent()
        self.reviewer = ReviewerAgent()
        self.tester = TesterAgent()
    
    def run(self, task: str = "对整个代码库进行智能化重构", repo_path: str = "."):
        """执行完整多Agent重构流程"""
        print("🚀 ClawRefactor 多 Agent 系统启动...\n")
        
        # 1. Orchestrator 制定计划
        plan = self.orchestrator.plan(task)
        print(f"📋 整体计划: {plan['steps']}\n")
        
        # 2. Analyzer 分析代码库
        analysis = self.analyzer.analyze_repo(repo_path)
        
        # 3. Refactor 执行重构
        refactored = []
        for root, _, files in os.walk(repo_path):
            for file_name in files:                     # 这里改成 file_name，避免 f 被误解析
                if file_name.endswith('.py') and file_name not in ['__init__.py']:
                    file_path = os.path.join(root, file_name)
                    if self.refactor.refactor_file(file_path, analysis):
                        refactored.append(file_path)
        
        # 4. Reviewer 审查
        review = self.reviewer.review(refactored)
        
        # 5. Tester 测试
        test_result = self.tester.run_tests(refactored)
        
        print("\n🎉 === ClawRefactor 完整闭环执行完成！===")
        print(f"✅ 重构文件数量: {len(refactored)}")
        print(f"✅ 最终状态: {test_result['final_status']}")
        
        return {
            "status": "success",
            "files_processed": len(refactored),
            "review_score": review["score"]
        }

# 为了兼容之前版本
def build_workflow():
    return ClawRefactorWorkflow()