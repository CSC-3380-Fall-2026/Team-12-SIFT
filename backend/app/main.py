
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException, UploadFile, File, Response, Depends
from backend.app.schemas import UserCreate, Media

from backend.app.users import (
    create_user,
    UserResponse,
    UserLogin,
    UserProfileUpdate,
    PasswordChange,
    authenticate_user,
    update_user_profile,
    update_user_password
)

from backend.app.annotations import (
    Annotation,
    AnnotationCreate,
    AnnotationUpdate,
    create_annotation,
    get_annotations,
    update_annotation,
    delete_annotation,
)

from backend.app.media import save_media, get_media, get_all_media
from backend.app.ocr import extract_text

from backend.app.quick_notes import (
    QuickNote,
    QuickNoteCreate,
    QuickNoteUpdate,
    create_quick_note,
    get_all_quick_notes,
    update_quick_note,
    delete_quick_note
)

from backend.app.schemas import(
    UserCreate,
    Media,
    Workspace,
    BoardCreate,
    BoardSummary,
    BoardPinsSave,
)

from backend.app.boards import(
    create_board,
    get_user_boards,
    get_board,
    save_board_pins,
)

from backend.app.auth import TokenResponse, create_access_token, get_current_user
from psycopg.errors import UniqueViolation
from uuid import UUID

# load env variables
from dotenv import load_dotenv
load_dotenv()

# start fastapi (backend) application
app = FastAPI()

# middleware call
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# fastapi endpoint
@app.get("/")
def root():
    return {"message": "SIFT's backend is running!"}

# media endpoints
@app.post("/media", response_model=Media, status_code=201)
async def upload_media_endpoint(file: UploadFile = File(...)):
    filename = file.filename or "unnamed"
    content_type = file.content_type or "application/octet-stream"
    if content_type.startswith("image/"):
        media_type = "image"
    elif content_type in (
        "application/pdf",
        "text/plain",
        "application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ):
        media_type = "document"
    else:
        raise HTTPException(status_code=415, detail="Unsupported file type")
    file_data = await file.read()
    try:
        return save_media(
            media_type=media_type,
            filename=filename,
            content_type=content_type,
            file_data=file_data,
        )
    finally:
        await file.close()

@app.get("/media", response_model=list[Media])
def get_all_media_endpoint():
    return get_all_media()

@app.get("/media/{media_id}")
def get_media_endpoint(media_id: UUID):
    media = get_media(media_id)
    if media is None:
        raise HTTPException(status_code=404, detail="Media not found")
    return Response(
        content=media.file_data,
        media_type=media.content_type,
    )

# ocr endpoint
@app.post("/media/{media_id}/ocr")
async def extract_text_endpoint(media_id: UUID):
    media = get_media(media_id)
    if media is None:
        raise HTTPException(status_code=404, detail="Error: Media not found.")
    if not media.content_type.startswith("image/"):
        raise HTTPException(status_code=415, detail="Warning: OCR is only supported for images.")
    extracted_text = await extract_text(
        file_data=media.file_data,
        filename=media.filename
    )
    return {
        "media_id": str(media_id),
        "filename": media.filename,
        "extracted_text": extracted_text
    }

# annotation endpoints
@app.post("/annotations", response_model=Annotation, status_code=201)
def create_annotation_endpoint(annotation: AnnotationCreate):
    return create_annotation(annotation)

@app.get("/annotations/{media_id}", response_model=list[Annotation])
def get_annotations_endpoint(media_id: str):
    return get_annotations(media_id)

@app.put("/annotations/{annotation_id}", response_model=Annotation)
def update_annotation_endpoint(annotation_id: int, update: AnnotationUpdate):
    annotation = update_annotation(annotation_id, update)
    if annotation is None:
        raise HTTPException(status_code=404, detail="Annotation not found")
    return annotation

@app.delete("/annotations/{annotation_id}")
def delete_annotation_endpoint(annotation_id: int):
    deleted = delete_annotation(annotation_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Annotation not found")
    return {"message": "Annotation deleted successfully"}

@app.post("/register", response_model=UserResponse, status_code=201)
def register_user(user: UserCreate):
    try:
        return create_user(user)
    except UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="Username or email address already in use. Please try a different one."
        )

# user auth endpoints
@app.post("/login", response_model=TokenResponse)
def login_user_endpoint(credentials: UserLogin):
    user = authenticate_user(credentials.identifier, credentials.password)
    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Error: Invalid username/email or password."
        )
    access_token = create_access_token(user.id)
    return TokenResponse(access_token=access_token, user=user)

@app.get("/users/me", response_model=UserResponse)
def get_current_user_endpoint(current_user: UserResponse = Depends(get_current_user)):
    return current_user

@app.patch("/users/me", response_model=UserResponse)
def update_user_profile_endpoint(update: UserProfileUpdate, current_user: UserResponse = Depends(get_current_user)):
    # make sure at least one field (username or email address) is provided by client
    if update.username is None and update.email is None:
        raise HTTPException(
            status_code=400,
            detail="Provide at least a username or an email address to update."
        )
    if update.username is not None and not update.username.strip(): # possible edge case (blank or whitespace-only names)
        raise HTTPException(
            status_code=400,
            detail="Username cannot be blank. Please enter a valid username."
        )
    try:
        updated_user = update_user_profile(current_user.id, update)
    except UniqueViolation: # do not allow duplicate usernames or email addresses
        raise HTTPException(
            status_code=409,
            detail="Error: This username or email is already taken."
        )
    # check for nonexistent users
    if updated_user is None:
        raise HTTPException(
            status_code=404,
            detail="Error: User not found."
        )
    return updated_user

@app.put("/users/me/password")
def update_user_password_endpoint(payload: PasswordChange, current_user: UserResponse = Depends(get_current_user)):
    updated = update_user_password(current_user.id, payload.curr_password, payload.new_password)
    if not updated:
        raise HTTPException(
            status_code=401,
            detail="Error: Current password is incorrect."
        )
    return {"message": "Success! Password was updated."}

# quick note endpoints
@app.post("/quick-notes", response_model=QuickNote, status_code=201)
def create_quick_note_endpoint(note: QuickNoteCreate):
    return create_quick_note(note.text)

@app.get("/quick-notes", response_model=list[QuickNote])
def get_all_quick_notes_endpoint():
    return get_all_quick_notes()

@app.put("/quick-notes/{note_id}", response_model=QuickNote)
def update_quick_note_endpoint(note_id: int, update: QuickNoteUpdate):
    note = update_quick_note(note_id, update.text)
    if note is None:
        raise HTTPException(status_code=404, detail="Error: Quick Note not found.")
    return note

@app.delete("/quick-notes/{note_id}")
def delete_quick_note_endpoint(note_id: int):
    deleted = delete_quick_note(note_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Error: Quick Note not found.")
    return {"message": "Confirmed: Quick Note deleted successfully."}


#create a baord
@app.post("/boards", response_model=BoardSummary, status_code=201)
def create_board_endpoint(board_data: BoardCreate, current_user: UserResponse = Depends(get_current_user)):
    name = board_data.name.strip()
    if not name: 
        raise HTTPException(status_code=400, detail="Board name cannot be empty")
    return create_board(current_user.id, name)

#get the boards of the user
@app.get("/boards", response_model+list[BoardSummary])
def get_boards_endpoint(current_user: UserResponse = Depends(get_current_user)):
    return get_user_boards(current_user.id)

#load the board and its pins
@app.get("/boards/{board_id}", response_model=Workspace)
def get_board_endpoint(board_id: UUID, current_user: UserResponse = Depends(get_current_user)):
    board = get_board(board_id, current_user.id)
    if board is None:
        raise HTTPException(status_code=404, detail="Error: board Note not found.")
    return board

#saves pins to board
@app.put("/boards/{board_id}/pins")
def save_board_pins_endpoint(board_id: UUID, board_data: BoardPinsSave, current_user: UserResponse = Depends(get_current_user)):
    saved = save_board_pins(board_id, current_user.id, board_data.pins)
    if not saved:
        raise HTTPException(status_code=404, detail="Error: board not found.")
    return {"message": "pins saved succesfuly"}


