from core.llm import generate

class ParserAgent:
    def run(self, text: str):
        prompt = f"""
        解析小说：
        1. 主线
        2. 爽点
        3. 悬念点
        4. 最佳40%截断位置
        
        小说：
        {text[:2000]}
        """
        result = generate(prompt)

        return {
            "analysis": result,
            "cut_ratio": 0.4
        }