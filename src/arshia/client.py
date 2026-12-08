import requests
import time

class RubikaClient:
    def __init__(self, token: str):
        self.token = token
        self.base_url = f"https://botapi.rubika.ir/v3/{token}/"

    def _post(self, method: str, data: dict = None):
        url = self.base_url + method
        headers = {"Content-Type": "application/json"}
        try:
            response = requests.post(url, json=data, headers=headers, timeout=30)
            response.raise_for_status()
            result = response.json()
            if result.get("status") == "TOO_REQUESTS":
                print("Rate limit hit! Sleeping 30s...")
                time.sleep(30)
            return result
        except requests.exceptions.RequestException as e:
            print(f"Error in API connection: {e}")
            return None

    def get_updates(self):
        return self._post("getUpdates", {})

    def send_message(self, chat_id: str, text: str):
        payload = {"chat_id": chat_id, "text": text}
        return self._post("sendMessage", payload)

    def send_message_with_keypad(self, chat_id: str, text: str, rows: list):
        payload = {
            "chat_id": chat_id,
            "text": text,
            "chat_keypad_type": "New",
            "chat_keypad": {
                "rows": rows,
                "resize_keyboard": True,
                "one_time_keyboard": False
            }
        }
        return self._post("sendMessage", payload)

    def remove_keypad(self, chat_id: str):
        payload = {
            "chat_id": chat_id,
            "chat_keypad_type": "Remove"
        }
        return self._post("editChatKeypad", payload)

    def send_message_with_inline_keypad(self, chat_id: str, text: str, rows: list):
        payload = {
            "chat_id": chat_id,
            "text": text,
            "inline_keypad": {
                "rows": rows
            }
        }
        return self._post("sendMessage", payload)
