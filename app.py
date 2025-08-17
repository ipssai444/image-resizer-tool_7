from flask import Flask, render_template, request, send_file
from PIL import Image
import io

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/resize', methods=['POST'])
def resize():
    # Get form data and the uploaded file
    file = request.files['image']
    width = int(request.form['width'])
    height = int(request.form['height'])

    # Open and resize the image
    img = Image.open(file.stream)
    resized_img = img.resize((width, height))

    # Save the new image to a bytes buffer
    img_bytes = io.BytesIO()
    # Use same format as original, or PNG if unknown
    format = img.format if img.format else 'PNG'
    resized_img.save(img_bytes, format=format)
    img_bytes.seek(0)

    # Send the image as a downloadable file
    return send_file(
        img_bytes,
        download_name=f'resized_image.{format.lower()}',
        as_attachment=True,
        mimetype=f'image/{format.lower()}'
    )

if __name__ == '__main__':
    app.run(debug=True)
