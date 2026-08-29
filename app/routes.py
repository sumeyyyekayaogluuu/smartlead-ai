from flask import Blueprint, jsonify, render_template, request

from app.database import lead_ekle, tum_leadler
from app.services.ai_service import AIServiceError, ai_service


pages_bp = Blueprint("pages", __name__)

api_bp = Blueprint("api", __name__)


@pages_bp.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@pages_bp.route("/dashboard", methods=["GET"])
def dashboard():
    return render_template("dashboard.html")


@api_bp.route("/sohbet", methods=["POST"])
def sohbet():
    data = request.get_json()

    if not data or not data.get("mesaj"):
        return jsonify({
            "basari": False,
            "hata": "Mesaj alanı zorunludur."
        }), 400

    mesaj = data["mesaj"]
    gecmis = data.get("gecmis", [])

    try:
        cevap = ai_service.yanit_uret(mesaj, gecmis)

        return jsonify({
            "basari": True,
            "cevap": cevap
        }), 200

    except AIServiceError:
        return jsonify({
            "basari": False,
            "hata": "Yapay zekâ servisine şu anda ulaşılamıyor."
        }), 503


@api_bp.route("/leads", methods=["POST"])
def create_lead():
    data = request.get_json()

    if not data:
        return jsonify({
            "basari": False,
            "hata": "Veri gönderilmedi."
        }), 400

    isim = data.get("isim")
    telefon = data.get("telefon")
    email = data.get("email")
    mesaj = data.get("mesaj", "")

    if not isim or not telefon or not email:
        return jsonify({
            "basari": False,
            "hata": "İsim, telefon ve e-posta alanları zorunludur."
        }), 400

    try:
        lead_ekle(isim, telefon, email, mesaj)

        return jsonify({
            "basari": True,
            "mesaj": "Lead başarıyla kaydedildi."
        }), 201

    except Exception:
        return jsonify({
            "basari": False,
            "hata": "Kayıt sırasında bir hata oluştu."
        }), 500


@api_bp.route("/leads", methods=["GET"])
def get_leads():
    try:
        leads = tum_leadler()

        lead_listesi = []

        for lead in leads:
            lead_listesi.append({
                "id": lead["id"],
                "isim": lead["isim"],
                "telefon": lead["telefon"],
                "email": lead["email"],
                "mesaj": lead["mesaj"],
                "tarih": lead["tarih"]
            })

        return jsonify({
            "basari": True,
            "leadler": lead_listesi
        }), 200

    except Exception:
        return jsonify({
            "basari": False,
            "hata": "Lead kayıtları alınırken bir hata oluştu."
        }), 500