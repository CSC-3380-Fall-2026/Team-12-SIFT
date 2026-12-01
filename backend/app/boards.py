

from uuid import UUID

from backend.app.database import get_db_connection
from backend.app.schemas import (Pin, Workspace, BoardSummary)

def create_board(user_id: UUID, name: str) -> BoardSummary:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor: execute(
                """
                INSERT INTO boards (user_id, name)
                VALUES(%s, %s)
                RETURNING id, name
                """,
                (user_id, name)
            )

            row= cursor.fetchone()

            return BoardSummary(
                id=row[0],
                name=row[1],
            )

def get_user_boards(user_id: UUID) -> list[BoardSummary]:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor: execute(
                """
                SELECT id, name
                FROM boards
                WHERE user_id = %s
                ORDER BY updated_at DESC
                """,
                (user_id,),
            )

            rows = cursor.fetchall()

            return[
                BoardSummary(
                    id=row[0],
                    name=row[1]
                )
                for row in rows
            ]

def get_board(board_id: UUID, user_id: UUID) -> Board | None:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor: execute(
                """
                SELECT id, name
                FROM boards
                WHERE id = %s AND user_id = %s
                """,
                (board_id, user_id),
            )

            board_row = cursor.fethone()

            if board_row is None:
                return None

            cursor.execute(
                """
                SELECT
                    id,
                    item_type,
                    x,
                    y,
                    width,
                    height,
                    placed,
                    media_id,
                    note_content
                FROM pins
                WHERE board_id = %s
                """,
                (board_id),
            )

            pin_rows = cursor.fetchall()

            pins = [
                Pin(
                    id=row[0],
                    item_type=row[1],
                    x=row[2],
                    y=row[3],
                    width=row[4],
                    height=row[5],
                    placed=row[6],
                    media_id=row[7],
                    note_content=row[8],
                )
                for row in pin_rows
            ]

            return Workspace(
                id=board_row[0],
                name=board_row[1],
                pins=pins.
            )

def save_board_pins(
    board_id: UUID,
    user_id: UUID,
    pins: list[Pin],
) -> bool:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor: execute(
                """
                UPDATE boards
                SET updated_at = NOW()
                WHERE id = %s AND user_id = %s
                RETURNING id
                """,
                (board_id, user_id),
            )

            if cursor.fetchone() is None:
                return False

            cursor.execute(
                """
                DELETE FROM pins
                WHERE board_id = %s
                """,
                (board_id,),
            )

            for pin in pins:
                cursor.execute(
                """
                INSERT INTO pins (
                    id,
                    board_id,
                    item_type,
                    x,
                    y,
                    width,
                    height,
                    placed,
                    media_id,
                    note_content
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (   
                    pin.id,
                    board_id,
                    pin.item_type,
                    pin.x,
                    pin.y,
                    pin.width,
                    pin.height,
                    pin.placed,
                    pin.media_id,
                    pin.note_content
                ),
            )
        
        return True
