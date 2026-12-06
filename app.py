import os
import pymysql
from flask import Flask, jsonify, request
from crypto_xor import decrypt_xor, encrypt_xor

app = Flask(__name__)


def xor_key() -> str:
    key = os.environ.get("HMIF_XOR_KEY")
    if not key:
        raise RuntimeError("Set environment variable HMIF_XOR_KEY terlebih dahulu.")
    return key


def get_conn():
    return pymysql.connect(
        host=os.environ["MYSQL_HOST"],
        port=int(os.environ.get("MYSQL_PORT", "3306")),
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        database=os.environ["MYSQL_DATABASE"],
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True,
    )


@app.get("/api/absensi")
def list_absensi():
    key = xor_key()
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT * FROM absensi_agenda ORDER BY id DESC")
        rows = cur.fetchall()
    for r in rows:
        r["nim"] = decrypt_xor(r["nim_enc"], key)
        r["catatan"] = decrypt_xor(r["catatan_enc"], key)
    return jsonify(rows)


@app.post("/api/absensi")
def create_absensi():
    key = xor_key()
    data = request.get_json(force=True)
    nim_enc = encrypt_xor(data["nim"], key)
    catatan_enc = encrypt_xor(data.get("catatan", ""), key)
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(
            "INSERT INTO absensi_agenda (agenda, nama_anggota, nim_enc, status, catatan_enc) "
            "VALUES (%s, %s, %s, %s, %s)",
            (data["agenda"], data["nama_anggota"], nim_enc, data["status"], catatan_enc),
        )
        new_id = cur.lastrowid
    return jsonify({"id": new_id, "nim_enc": nim_enc, "catatan_enc": catatan_enc}), 201


@app.put("/api/absensi/<int:row_id>")
def update_absensi(row_id: int):
    key = xor_key()
    data = request.get_json(force=True)
    catatan_enc = encrypt_xor(data.get("catatan", ""), key)
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(
            "UPDATE absensi_agenda SET status=%s, catatan_enc=%s WHERE id=%s",
            (data["status"], catatan_enc, row_id),
        )
    return jsonify({"updated": row_id})


@app.delete("/api/absensi/<int:row_id>")
def delete_absensi(row_id: int):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("DELETE FROM absensi_agenda WHERE id=%s", (row_id,))
    return jsonify({"deleted": row_id})


@app.get("/api/tugas")
def list_tugas():
    key = xor_key()
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT * FROM tugas_pengurus ORDER BY id DESC")
        rows = cur.fetchall()
    for r in rows:
        r["instruksi"] = decrypt_xor(r["instruksi_enc"], key)
    return jsonify(rows)


@app.post("/api/tugas")
def create_tugas():
    key = xor_key()
    data = request.get_json(force=True)
    instruksi_enc = encrypt_xor(data.get("instruksi", ""), key)
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(
            "INSERT INTO tugas_pengurus (judul, pic, tenggat, prioritas, status, instruksi_enc) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (data["judul"], data["pic"], data["tenggat"], data["prioritas"], data["status"], instruksi_enc),
        )
        new_id = cur.lastrowid
    return jsonify({"id": new_id, "instruksi_enc": instruksi_enc}), 201


@app.get("/api/arsip")
def list_arsip():
    key = xor_key()
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT * FROM arsip_kegiatan ORDER BY id DESC")
        rows = cur.fetchall()
    for r in rows:
        r["tautan"] = decrypt_xor(r["tautan_enc"], key)
    return jsonify(rows)


@app.post("/api/arsip")
def create_arsip():
    key = xor_key()
    data = request.get_json(force=True)
    tautan_enc = encrypt_xor(data["tautan"], key)
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(
            "INSERT INTO arsip_kegiatan (kegiatan, tanggal, kategori, penyimpanan, tautan_enc) "
            "VALUES (%s, %s, %s, %s, %s)",
            (data["kegiatan"], data["tanggal"], data["kategori"], data["penyimpanan"], tautan_enc),
        )
        new_id = cur.lastrowid
    return jsonify({"id": new_id, "tautan_enc": tautan_enc}), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
