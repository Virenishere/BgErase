from rembg import remove, new_session

session = new_session("u2net")

def remove_background(image : bytes):
    output = remove(
        image, 
        session=session
    )
    return output