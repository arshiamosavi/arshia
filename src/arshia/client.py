import requests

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
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"خطا در ارتباط با API: {e}")
            return None

    def get_updates(self, start_id: str = None):
        payload = {}
        if start_id:
            payload["start_id"] = start_id
        return self._post("getUpdates", payload)

    def send_message(self, chat_id: str, text: str):
        payload = {"chat_id": chat_id, "text": text}
        return self._post("sendMessage", payload)
