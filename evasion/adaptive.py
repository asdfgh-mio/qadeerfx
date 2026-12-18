# evasion/adaptive.py
import asyncio


class AdaptiveController:
    def __init__(self):
        self.delay = 0.0
        self.concurrency_scale = 1.0

    def on_429(self):
        self.delay = min(self.delay + 0.05, 2.0)
        self.concurrency_scale = max(self.concurrency_scale * 0.9, 0.2)

    def on_403(self):
        self.delay = min(self.delay + 0.01, 1.0)

    def on_200(self):
        self.delay = max(self.delay * 0.95, 0.0)
        self.concurrency_scale = min(self.concurrency_scale * 1.02, 1.5)

    async def sleep(self):
        if self.delay > 0:
            await asyncio.sleep(self.delay)