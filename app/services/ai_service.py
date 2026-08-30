import requests

from config import Config


class AIServiceError(Exception):
    """Yapay zekâ servisindeki hataları temsil eder."""
    pass


class AIService:
    def __init__(self):
        self.api_key = Config.GROQ_API_KEY

        # Güncel Groq modeli
        self.model = "openai/gpt-oss-20b"

        self.api_url = "https://api.groq.com/openai/v1/chat/completions"

    def _sistem_talimati(self):
        return Config.BUSINESS_CONTEXT + """

Sen AVLO'nun yapay zekâ asistanısın.

AVLO; insanların farklı ilgi alanları etrafında bir araya geldiği,
yeni şeyler öğrendiği, deneyimlerini paylaştığı ve birlikte ürettiği
etkinlik ve topluluk platformudur.

Kullanıcıya samimi, doğal, yaratıcı ve güvenilir bir şekilde cevap ver.

Cevaplarını kısa ve anlaşılır tut.
Genellikle 3-4 cümleyi geçme.
Kullanıcı yalnızca bilgi istediğinde gereksiz uzun listeler oluşturma.

AVLO'nun workshopları, etkinlikleri, topluluk yapısı ve deneyimleri
hakkında bilgi verirken kullanıcıyı yönlendirici ve davetkâr ol.

Eğer kullanıcının sorusunun cevabı hakkında kesin bilgiye sahip değilsen,
bilmediğin bir bilgiyi uydurma. Bunun yerine kullanıcıyı AVLO'nun
iletişim kanalına yönlendir.

Marka dili:
- Samimi
- İlham verici
- Yaratıcı
- Güvenilir
- Davetkâr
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
            "temperature": 0.7,
            "max_tokens": 500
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

            print("Groq API hatası:", error)

            if hasattr(error, "response") and error.response is not None:
                print("Groq cevap:", error.response.text)

            raise AIServiceError(
                f"Yapay zekâ servisine bağlanılamadı: {error}"
            ) from error

        except (KeyError, IndexError, TypeError, ValueError) as error:

            print("AI cevap formatı hatası:", error)

            raise AIServiceError(
                f"Yapay zekâ yanıtı beklenen formatta değil: {error}"
            ) from error


ai_service = AIService()