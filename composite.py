from PIL import Image
import uuid

def composite_face(face_path, template_path):
    face = Image.open(face_path).convert("RGBA")
    template = Image.open(template_path).convert("RGBA")

    # Resize face to fit template
    face = face.resize((300, 300))

    # Coordinates where face should be placed
    x, y = 200, 150

    template.paste(face, (x, y), face)

    out_path = f"static/final_{uuid.uuid4()}.png"
    template.save(out_path)
    return out_path
