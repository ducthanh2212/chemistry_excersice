import psycopg2
from psycopg2.extras import RealDictCursor

class ChemDB:
    def __init__(self):
        self.conn = psycopg2.connect(
            host="localhost", database="chemistry_db",
            user="admin", password="password123"
        )

    def get_all_reactions(self):
        with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
            # Lấy toàn bộ phản ứng và chi tiết chất tham gia/sản phẩm
            query = """
            SELECT r.id, r.equation_text, rc.substance_id, rc.role, s.formula
            FROM reactions r
            JOIN reaction_components rc ON r.id = rc.reaction_id
            JOIN substances s ON rc.substance_id = s.id
            """
            cur.execute(query)
            return cur.fetchall()

    def get_substances(self):
        with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT id, formula FROM substances")
            return {row['formula']: row['id'] for row in cur.fetchall()}