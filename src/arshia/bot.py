import time
from .client import RubikaClient

class ArshiaBot:
    def __init__(self, token: str):
        self.client = RubikaClient(token)
        self.handlers = {}
        self.next_offset_id = None
        self.running = True

    def on(self, command: str):
        def decorator(func):
            self.handlers[command] = func
            return func
        return decorator

    def _handle_update(self, item: dict):
        try:
            update_type = item.get("type")
            if update_type != "NewMessage":
                return

            new_message = item.get("new_message", {})
            text = new_message.get("text", "")
            chat_id = item.get("chat_id")

            if not text or not chat_id:
                return
            
            for command, handler in self.handlers.items():
                if command in text:
                    handler(self, chat_id, text)
                    return
        except Exception as e:
            print(f"Error processing update: {e}")

    def poll(self, interval: float = 2.0):
        print("Arshia bot started...")
        while self.running:
            response = self.client.get_updates(next_offset_id=self.next_offset_id)
            
            if response and response.get("status") == "OK":
                data = response.get("data", {})
                updates = data.get("updates", [])
                
                for item in updates:
                    self._handle_update(item)
                
                new_offset = data.get("next_offset_id")
                if new_offset:
                    self.next_offset_id = new_offset
                    
            time.sleep(interval)
