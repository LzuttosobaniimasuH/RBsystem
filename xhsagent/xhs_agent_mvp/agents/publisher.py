import config

class PublisherAgent:
    def publish(self, content):
        if not config.ENABLE_PUBLISH:
            print("\n【模拟发布】")
            print(content[:200])
            return {"post_id": 12345}

        # 这里你后续接 Playwright
        print("真实发布逻辑待实现")