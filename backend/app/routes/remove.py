from pathlib import Path

from fastapi import APIRouter, UploadFile, File , HTTPException
from fastapi.responses import Response

from app.services.bg_removal import remove_background

router = APIRouter()

# create a outputs folder if it is not create yet
OUTPUT_DIR = Path("ouputs")
OUTPUT_DIR.mkdir(exist_ok=True)

@router.post("/remove-background")
async def remove_image(file: UploadFile = File(...)):
    
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Please upload image first"
        )
    
    image = await file.read()

    if not image:
        raise HTTPException(
            status_code=400, 
            detail="Uploaded image is empty"
        )

    result = remove_background(image) 

    # save processed image locally 
    output_path = OUTPUT_DIR / f"{Path(file.filename or 'image').stem}_no_bg.png"
    output_path.write_bytes(result)

    return Response(
        content=result,
        media_type="image/png",
        headers={
            "Content-Disposition": f'attachment; filename="{output_path.name}"'
        }
    )