from uuid import UUID
from backend.app.database import get_db_connection
from backend.app.schemas import (
    Workspace,
    WorkspaceSummary,
    Pin, PinCreate, PinUpdate
)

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
            return Workspace(id=workspace_row[0], name=workspace_row[1], pins=pins)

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

def update_pin():
    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(

            )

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