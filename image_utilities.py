from PIL import Image, ImageTk, ImageDraw

def resize_image_TK(file, *size):
    name_img = Image.open(file)
    name_img = name_img.resize(size)
    result = ImageTk.PhotoImage(name_img)
    return result

def rounded_image(width, height, radius, color="#4CAF50"):
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((0, 0, width, height), radius=radius, fill=color)
    return ImageTk.PhotoImage(image)
