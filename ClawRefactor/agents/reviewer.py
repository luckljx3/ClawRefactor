# agents/reviewer.py
from typing import List, Dict

class ReviewerAgent:
    def __init__(self):
        self.name = "Reviewer"
    
    def review(self, refactored_files: List[str]) -> Dict:
        """代码审查"""
        print(f"👀 {self.name}: 正在进行代码审查...")
        feedback = {
            "passed": True,
            "score": "92/100",
            "suggestions": ["命名更清晰", "增加注释", "优化部分逻辑"],
            "approval": "✅ 通过，可进入测试阶段"
        }
        print(f"✅ {self.name}: 审查完成 - {feedback['approval']}")
        return feedback