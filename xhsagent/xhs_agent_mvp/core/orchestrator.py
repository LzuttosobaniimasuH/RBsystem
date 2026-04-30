from agents.parser import ParserAgent
from agents.rewriter import RewriteAgent
from agents.evaluator import EvaluatorAgent
from agents.publisher import PublisherAgent
from agents.analytics import AnalyticsAgent

class Orchestrator:
    def __init__(self):
        self.parser = ParserAgent()
        self.rewriter = RewriteAgent()
        self.evaluator = EvaluatorAgent()
        self.publisher = PublisherAgent()
        self.analytics = AnalyticsAgent()

    def run(self, text):
        print("1️⃣ 解析")
        parsed = self.parser.run(text)

        print("2️⃣ 改写")
        variants = self.rewriter.run(parsed)

        print("3️⃣ 选择最佳")
        best = self.evaluator.select(variants)

        print("4️⃣ 发布")
        post = self.publisher.publish(best)

        print("5️⃣ 数据分析")
        data = self.analytics.fetch(post["post_id"])
        self.analytics.analyze(data)