import time
import os
from .client import RubikaClient

class ArshiaBot:
    def __init__(self, token: str):
        self.client = RubikaClient(token)
        self.message_handlers = {}
        self.button_handlers = {}
        self.seen_file = "seen_messages.txt"
        self.seen_messages = self._load_seen()
        self.running = True

    def _load_seen(self):
        if os.path.exists(self.seen_file):
            with open(self.seen_file, "r") as f:
                return set(f.read().splitlines())
        return set()

    def _save_seen(self):
        with open(self.seen_file, "w") as f:
            for msg_id in self.seen_messages:
                f.write(f"{msg_id}\n")

    def on(self, command: str):
        def decorator(func):
            self.message_handlers[command] = func
            return func
        return decorator

    def on_button(self, button_id: str):
        def decorator(func):
            self.button_handlers[button_id] = func
            return func
        return decorator

    def _handle_update(self, item: dict):
        try:
            update_type = item.get("type")
            
            if update_type == "NewMessage":
                msg_id = item.get("new_message", {}).get("message_id")
                if msg_id in self.seen_messages:
                    return
                
                text = item.get("new_message", {}).get("text", "")
                chat_id = item.get("chat_id")

                if text and chat_id:
                    for command, handler in self.message_handlers.items():
                        if command in text:
                            handler(self, chat_id, text)
                            break
                
                self.seen_messages.add(msg_id)
                self._save_seen()

            elif update_type == "InlineMessage":
                button_id = item.get("aux_data", {}).get("button_id")
                chat_id = item.get("chat_id")
                
                if button_id in self.button_handlers:
                    self.button_handlers[button_id](self, chat_id, button_id)

        except Exception as e:
            print(f"Error processing update: {e}")

    def poll(self, interval: float = 3.0):
        print("Arshia bot started...")
        while self.running:
            response = self.client.get_updates()
            
            if response and response.get("status") == "OK":
                data = response.get("data", {})
                updates = data.get("updates", [])
                
                for item in updates:
                    self._handle_update(item)
                    
            time.sleep(interval)
