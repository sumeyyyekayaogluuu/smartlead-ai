import requests

from config import Config


class AIServiceError(Exception):
    """Yapay zekâ servisindeki hataları temsil eder."""
    pass


class AIService:
    def __init__(self):
        self.api_key = Config.GROQ_API_KEY
        self.model = "llama-3.1-8b-instant"
        self.api_url = "https://api.groq.com/openai/v1/chat/completions"

    def _sistem_talimati(self):
        return Config.BUSINESS_CONTEXT + """

Cevaplarını kısa ve anlaşılır tut.
En fazla 3-4 cümle kullan.
Kullanıcı sadece bilgi istediğinde gereksiz uzun listeler oluşturma.
AVLO'nun samimi, ilham verici, yaratıcı, güvenilir ve davetkâr marka dilini kullan.
"""

    def yanit_uret(self, mesaj, gecmis):
        if not self.api_key:
            return "Demo modu: Şu anda yapay zekâ servisi yapılandırılmamış."

        messages = [
            {
                "role": "system",
                "content": self._sistem_talimati()
            }
        ]

        messages.extend(gecmis)

        messages.append(
            {
                "role": "user",
                "content": mesaj
            }
        )

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.7
        }

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        try:
            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            return data["choices"][0]["message"]["content"]

        except requests.RequestException as error:
            raise AIServiceError(
                f"Yapay zekâ servisine bağlanılamadı: {error}"
            ) from error

        except (KeyError, IndexError, TypeError, ValueError) as error:
            raise AIServiceError(
                f"Yapay zekâ yanıtı beklenen formatta değil: {error}"
            ) from error


ai_service = AIService()