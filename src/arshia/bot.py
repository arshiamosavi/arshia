import time
from .client import RubikaClient

class ArshiaBot:
    def __init__(self, token: str):
        self.client = RubikaClient(token)
        self.handlers = {}
        self.last_update_id = None
        self.running = True

    def on(self, command: str):
        def decorator(func):
            self.handlers[command] = func
            return func
        return decorator

    def _handle_update(self, update: dict):
        try:
            new_message = update.get("update", {}).get("new_message", {})
            text = new_message.get("text", "")
            chat_id = update.get("update", {}).get("chat_id")
            if not text or not chat_id:
                return
            
            for command, handler in self.handlers.items():
                if command in text:
                    handler(self, chat_id, text)
                    return
        except Exception as e:
            print(f"خطا در پردازش آپدیت: {e}")

    def poll(self, interval: float = 2.0):
        print("ربات arshia روشن شد...")
        while self.running:
            updates = self.client.get_updates(start_id=self.last_update_id)
            if updates and updates.get("status") == "OK":
                for item in updates.get("updates", []):
                    self.last_update_id = item.get("update_id", self.last_update_id)
                    self._handle_update(item)
            time.sleep(interval)
