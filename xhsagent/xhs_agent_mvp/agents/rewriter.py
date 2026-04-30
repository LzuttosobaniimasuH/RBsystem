from core.llm import generate

class RewriteAgent:
    def run(self, parsed):
        variants = []

        for i in range(3):
            prompt = f"""
            改写成小红书爆款：
            
            要求：
            - 前40%内容
            - 强冲突
            - 强悬念结尾
            - 引导付费
            
            内容：
            {parsed["analysis"]}
            """
            variants.append(generate(prompt))

        return variants