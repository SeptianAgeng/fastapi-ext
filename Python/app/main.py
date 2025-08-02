from fastapi import FastAPI, Depends ,HTTPException   
from scalar_fastapi import get_scalar_api_reference
from app.database import get_db_session, Note
from sqlmodel import Session, select
from app.schema import NoteCreate, NoteRead
app = FastAPI(
    tittle="My FastAPI Application",
    version="1.0.0",
)

# def handle_param(limit:int, filter: str = None):
#     return {
#         "message": "Hello, World!",
#         "limit": limit,
#         "filter": filter
#     }

@app.get("/notes", response_model=list[NoteRead])
def get_notes( db: Session = Depends(get_db_session)):
    notes = db.exec(select(Note)).all()
    return notes

@app.get("/notes/{note_id}", response_model=NoteRead)
def get_note(note_id,db: Session = Depends(get_db_session)):
    note = db.get(Note, note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@app.post("/notes", response_model=NoteRead)
def create_note(note: NoteCreate, db: Session = Depends(get_db_session)):
    new_note = Note(title=note.title, content=note.content)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note

@app.patch("/notes/{note_id}", response_model=NoteRead)
def update_note(note_id: int, note: NoteCreate, db: Session = Depends(get_db_session)):
    existing_note = db.get(Note, note_id)
    if not existing_note :
        raise HTTPException(status_code=404, detail="Note not found")
    existing_note.title = note.title
    existing_note.content = note.content
    db.commit()
    db.refresh(existing_note)
    return existing_note

@app.delete("/notes/{note_id}", response_model=NoteRead)
def delete_note(note_id: int, db: Session = Depends(get_db_session)):
    note = db.get(Note, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(note)
    db.commit()
    return note

@app.get("/scalar")
def scalar():
    return get_scalar_api_reference(
        openapi_url="/openapi.json",
        title="Fast API",
    )

# @app.get("/scalar", include_in_schema=False)
# async def scalar_html():
#     if app.openapi_url is None:
#         raise ValueError("OpenAPI schema is not available.")
#     return get_scalar_api_reference(
#         openapi_url=app.openapi_url,
#         title=app.title,
#     )