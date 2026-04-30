import random
import json

class AnalyticsAgent:
    def fetch(self, post_id):
        return {
            "ctr": random.uniform(0.05, 0.2),
            "read": random.uniform(0.3, 0.8),
            "pay": random.uniform(0.01, 0.1)
        }

    def analyze(self, data):
        print("\n【数据】", data)

        if data["ctr"] < 0.1:
            print("👉 标题/封面问题")
        if data["read"] < 0.5:
            print("👉 节奏问题")
        if data["pay"] < 0.05:
            print("👉 卡点问题")

        with open("data/logs.json", "a") as f:
            f.write(json.dumps(data) + "\n")