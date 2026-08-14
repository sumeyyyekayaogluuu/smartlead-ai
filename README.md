# SmartLead AI – AVLO

SmartLead AI, AVLO deneyim platformu için geliştirilen yapay zekâ destekli bir müşteri iletişim ve lead yönetim sistemidir.

Sistem, kullanıcıların AVLO hakkında yapay zekâya soru sormasını, verilen cevapları görüntülemesini ve iletişim bilgilerini bırakarak kayıt oluşturmasını sağlar. Oluşturulan lead kayıtları B2B yönetim panelinden görüntülenebilir.

## Projenin Amacı

Projenin amacı, AVLO platformuna gelen kullanıcıların sorularını yapay zekâ ile yanıtlamak ve potansiyel müşterilerin iletişim bilgilerini düzenli şekilde kaydetmektir.

## Kullanılan Teknolojiler

- Python
- Flask
- Groq API
- SQLite
- Flask-CORS
- HTML / CSS / JavaScript
- Wix
- GitHub
- Render

## Sistem Yapısı

### B2C – Karşılama / AI Asistanı

Kullanıcı:

1. AVLO hakkında bir soru yazar.
2. "Sor" butonuna basar.
3. SmartLead AI soruyu Groq API üzerinden işler.
4. Yapay zekâ tarafından oluşturulan cevap kullanıcıya gösterilir.
5. Kullanıcı isterse isim ve telefon bilgilerini bırakarak iletişim kaydı oluşturabilir.

### B2B – Yönetim Paneli

Oluşturulan lead kayıtları Wix Kontrol Paneli içerisindeki yönetim panelinden görüntülenebilir.

Panel üzerinden kayıtların;

- İsim
- Telefon
- Mesaj
- Tarih

bilgileri görüntülenebilir.

## API Endpointleri

### Sağlık Kontrolü

```text
GET /health