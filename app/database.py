import sqlite3

from flask import current_app, g


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(
            current_app.config["DATABASE_URL"]
        )
        g.db.row_factory = sqlite3.Row

    return g.db


def init_db(app):
    with app.app_context():
        db = get_db()

        db.execute("""
            CREATE TABLE IF NOT EXISTS leads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                isim TEXT NOT NULL,
                telefon TEXT NOT NULL,
                email TEXT,
                mesaj TEXT,
                tarih TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Daha önce oluşturulmuş veritabanına email sütununu ekler
        kolonlar = db.execute(
            "PRAGMA table_info(leads)"
        ).fetchall()

        kolon_isimleri = [kolon["name"] for kolon in kolonlar]

        if "email" not in kolon_isimleri:
            db.execute(
                "ALTER TABLE leads ADD COLUMN email TEXT"
            )

        db.commit()


def lead_ekle(isim, telefon, email, mesaj):
    db = get_db()

    db.execute(
        """
        INSERT INTO leads (isim, telefon, email, mesaj)
        VALUES (?, ?, ?, ?)
        """,
        (isim, telefon, email, mesaj)
    )

    db.commit()


def tum_leadler():
    db = get_db()

    return db.execute(
        """
        SELECT id, isim, telefon, email, mesaj, tarih
        FROM leads
        ORDER BY tarih DESC
        """
    ).fetchall()


def close_db(e=None):
    db = g.pop("db", None)

    if db is not None:
        db.close()