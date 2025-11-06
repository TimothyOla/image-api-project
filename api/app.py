from flask import Flask, request, jsonify
from PIL import Image
import os

app = Flask(__name__)

UPLOAD_FOLDER = '/images'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['image']
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    # Resize image
    resized_path = os.path.join(UPLOAD_FOLDER, 'resized_' + file.filename)
    with Image.open(path) as img:
        img.thumbnail((200, 200))
        img.save(resized_path)

    return jsonify({
        'message': 'Image uploaded and resized successfully!',
        'original': f'/images/{file.filename}',
        'resized': f'/images/resized_{file.filename}'
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3020)
