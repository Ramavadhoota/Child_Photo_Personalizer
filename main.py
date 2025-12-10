import uuid
import shutil
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from utils.generate_portrait import generate_portrait

app = FastAPI()

# Allow frontend (Next.js)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files (generated images)
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def root():
    return {"message": "Backend running successfully!"}


@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    # Save uploaded image
    file_ext = file.filename.split(".")[-1]
    input_path = f"static/input_{uuid.uuid4()}.{file_ext}"

    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Generate portrait + watermark
    output_path = generate_portrait(input_path)

    # Return path that frontend can display
    return {
        "status": "success",
        "output_url": f"http://127.0.0.1:5001/{output_path}"
    }
