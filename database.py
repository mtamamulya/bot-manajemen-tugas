# database.py
# [Dikerjakan Orang A] Semua fungsi SQL: Insert, Select, Update, Delete
import sqlite3

DB_NAME = "tugas.db"


def get_connection():
    """Buka koneksi ke database SQLite."""
    return sqlite3.connect(DB_NAME)


def init_db():
    """Buat tabel tugas kalau belum ada. Panggil sekali saat bot start."""
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tugas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama TEXT NOT NULL,
                deadline TEXT,
                status TEXT NOT NULL DEFAULT 'Pending',
                dibuat_oleh TEXT,
                server_id INTEGER
            )
        """)
        conn.commit()


def tambah_tugas(nama: str, deadline: str, dibuat_oleh: str, server_id: int) -> int:
    """Simpan tugas baru. Mengembalikan id tugas."""
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO tugas (nama, deadline, dibuat_oleh, server_id) VALUES (?, ?, ?, ?)",
            (nama, deadline, dibuat_oleh, server_id),
        )
        conn.commit()
        return cur.lastrowid


def list_tugas(server_id: int, termasuk_selesai: bool = False) -> list:
    """Ambil semua tugas untuk satu server."""
    query = "SELECT id, nama, deadline, status, dibuat_oleh FROM tugas WHERE server_id = ?"
    if not termasuk_selesai:
        query += " AND status != 'Done'"
    query += " ORDER BY id"
    with get_connection() as conn:
        return conn.execute(query, (server_id,)).fetchall()


def ubah_status(id_tugas: int, status: str) -> bool:
    """Ubah status tugas ('Pending', 'In Progress', 'Done'). True kalau berhasil."""
    with get_connection() as conn:
        cur = conn.execute(
            "UPDATE tugas SET status = ? WHERE id = ?", (status, id_tugas)
        )
        conn.commit()
        return cur.rowcount > 0


def hapus_tugas(id_tugas: int) -> bool:
    """Hapus tugas dari database. True kalau berhasil."""
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM tugas WHERE id = ?", (id_tugas,))
        conn.commit()
        return cur.rowcount > 0
