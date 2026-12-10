from uuid import UUID
from backend.app.database import get_db_connection
from backend.app.schemas import (Workspace, WorkspaceSummary, Pin, PinCreate, PinUpdate, Stroke, StrokeCreate)
from psycopg.types.json import Jsonb

# small helper function to build a Pin from postgresql db row
# assumes that all pin queries select in this column order 
def row_to_pin(row):
    return Pin(
        id=row[0],
        item_type=row[1],
        x=row[2], y=row[3],
        placed=row[4],
        width=row[5], height=row[6],
        media_id=row[7], note_content=row[8]
    )

def row_to_stroke(row):
    return Stroke(
        id=row[0], 
        points=row[1]
    )

# workspace functions (create one, access all, access single, update, and delete workspace)

def create_workspace(user_id: UUID, name: str) -> Workspace:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO workspaces (user_id, name)
                VALUES (%s, %s)
                RETURNING id, name
                """,
                (user_id, name)
            )
            # select a single row
            row = cursor.fetchone()
            if row is None:
                raise RuntimeError("Error: Unable to create workspace. Please try again.")
            return Workspace(id=row[0], name=row[1], pins=[])

def get_workspaces(user_id: UUID) -> list[WorkspaceSummary]:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name
                FROM workspaces
                WHERE user_id = %s
                ORDER BY updated_at DESC;
                """,
                (user_id,)
            )
            # this time get all the rows not just one
            rows = cursor.fetchall()
            if rows is None:
                raise RuntimeError("Error: Unable to access your workspaces. Please try again.")
            return [WorkspaceSummary(id=row[0], name=row[1]) for row in rows]

def get_workspace(workspace_id: UUID, user_id: UUID) -> Workspace | None:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name
                FROM workspaces
                WHERE id = %s AND user_id = %s
                """,
                (workspace_id, user_id)
            )
            # this is to handle either nonexistent boards
            # or those owned by some other user
            workspace_row = cursor.fetchone()
            if workspace_row is None:
                return None
            cursor.execute(
                """
                SELECT id, item_type, x, y, placed, width, height, media_id, note_content
                FROM pins
                WHERE workspace_id = %s
                ORDER BY created_at ASC; 
                """,
                (workspace_id,)
            )
            pin_rows = cursor.fetchall()
            pins = [row_to_pin(row) for row in pin_rows]

            cursor.execute(
                """
                SELECT id, points
                FROM strokes
                WHERE workspace_id = %s
                ORDER BY created_at ASC;
                """,
                (workspace_id,)
            )
            stroke_rows = cursor.fetchall()
            strokes = [row_to_stroke(row) for row in stroke_rows]

            return Workspace(id=workspace_row[0], name=workspace_row[1], pins=pins, strokes=strokes)

def update_workspace(workspace_id: UUID, user_id: UUID, name: str) -> WorkspaceSummary | None:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE workspaces
                SET name = %s, updated_at = CURRENT_TIMESTAMP
                WHERE id = %s AND user_id = %s
                RETURNING id, name
                """,
                (name, workspace_id, user_id)
            )
            # select a single row
            row = cursor.fetchone()
            if row is None:
                return None
            return WorkspaceSummary(id=row[0], name=row[1])

def delete_workspace(workspace_id: UUID, user_id: UUID) -> bool:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM workspaces
                WHERE id = %s AND user_id = %s
                RETURNING id
                """,
                (workspace_id, user_id)
            )
            # fetch deleted row
            deleted_row = cursor.fetchone()
            return deleted_row is not None

# pin functions (create, update, and delete)

def create_pin(workspace_id: UUID, user_id: UUID, pin: PinCreate) -> Pin | None:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id
                FROM workspaces
                WHERE id = %s AND user_id = %s
                """,
                (workspace_id, user_id)
            )
            row = cursor.fetchone()
            if row is None:
                return None
            cursor.execute(
                """
                INSERT INTO pins (workspace_id, item_type, x, y, placed, width, height, media_id, note_content)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING id, item_type, x, y, placed, width, height, media_id, note_content
                """,
                (workspace_id, pin.item_type, pin.x, pin.y, pin.placed, pin.width, pin.height, pin.media_id, pin.note_content)
            )
            row = cursor.fetchone()
            cursor.execute(
                """
                UPDATE workspaces
                SET updated_at = CURRENT_TIMESTAMP
                WHERE id = %s
                """,
                (workspace_id,)
            )
            return row_to_pin(row)

def update_pin(pin_id: UUID, user_id: UUID, update: PinUpdate) -> Pin | None:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT pins.id, pins.item_type, pins.x, pins.y, pins.placed, pins.width, pins.height, pins.media_id, pins.note_content
                FROM pins
                JOIN workspaces
                ON pins.workspace_id = workspaces.id
                WHERE pins.id = %s AND workspaces.user_id = %s
                """,
                (pin_id, user_id,)
            )
            row = cursor.fetchone()
            if row is None:
                return None

            item_type = update.item_type if update.item_type is not None else row[1]
            x = update.x if update.x is not None else row[2]
            y = update.y if update.y is not None else row[3]
            placed = update.placed if update.placed is not None else row[4]
            width = update.width if update.width is not None else row[5]
            height = update.height if update.height is not None else row[6]
            media_id = update.media_id if update.media_id is not None else row[7]
            note_content = update.note_content if update.note_content is not None else row[8]

            if update.item_type == "note":
                media_id = None
            elif update.item_type == "media":
                note_content = None

            updated_pin = Pin(
                id=row[0],
                item_type=item_type,
                x=x, y=y, placed=placed,
                width=width, height=height,
                media_id=media_id,
                note_content=note_content,
            )

            cursor.execute(
                """
                UPDATE pins
                SET
                    item_type = %s,
                    x = %s, y = %s,
                    placed = %s,
                    width = %s, height = %s,
                    media_id = %s,
                    note_content = %s,
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = %s
                RETURNING id, item_type, x, y, placed, width, height, media_id, note_content
                """,
                (
                    updated_pin.item_type,
                    updated_pin.x,
                    updated_pin.y,
                    updated_pin.placed,
                    updated_pin.width,
                    updated_pin.height,
                    updated_pin.media_id,
                    updated_pin.note_content,
                    pin_id,
                ),
            )
            # get single row
            updated_row = cursor.fetchone()
            if updated_row is None:
                return None
            return row_to_pin(updated_row)

def delete_pin(pin_id: UUID, user_id: UUID) -> bool:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM pins
                USING workspaces
                WHERE pins.workspace_id = workspaces.id AND pins.id = %s AND workspaces.user_id = %s
                RETURNING pins.id
                """,
                (pin_id, user_id)
            )
            # get single row
            deleted_row = cursor.fetchone()
            return deleted_row is not None

#stroke functions
def create_stroke(workspace_id: UUID, user_id: UUID, stroke: StrokeCreate) -> Stroke | None:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id FROM workspaces WHERE id = %s AND user_id = %s",
                (workspace_id, user_id)
            )
            if cursor.fetchone() is None:
                return None
            points = [point.model_dump() for point in stroke.points]
            cursor.execute(
                """
                INSERT INTO strokes (workspace_id, points)
                VALUES (%s, %s)
                RETURNING id, points
                """,
                (workspace_id, Jsonb(points))
            )
            row = cursor.fetchone()
            if row is None:
                raise RuntimeError("unable to save drawing")
            cursor.execute(
                "UPDATE workspaces SET updated_at = CURRENT_TIMESTAMP WHERE id = %s",
                (workspace_id,)
            )
            return row_to_stroke(row)

def delete_stroke(stroke_id: UUID, user_id: UUID) -> bool:
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM strokes
                USING workspaces
                WHERE strokes.workspace_id = workspaces.id AND strokes.id = %s AND workspaces.user_id = %s
                RETURNING strokes.id
                """,
                (stroke_id, user_id)
            )
            return cursor.fetchone() is not None