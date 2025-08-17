# Image Resizer Tool

A simple and user-friendly web application to resize images, built with Python, Flask, and Pillow as part of my Elevate Labs Internship.

## 🚀 Features

- Upload and resize any image (JPG, PNG, etc.) to custom dimensions.
- Instant download of the resized image—no need to save files on the server.
- Clean and responsive interface for easy use.
- Powered by Python and open-source libraries.

## 📦 Project Structure

image-resizer-tool/
├── app.py
├── templates/
│ └── index.html
├── images/ # For batch or future features (optional)
├── output/ # For batch or future features (optional)
└── README.md


## 🛠️ How to Run

1. **Clone the repository:**
    ```
    git clone https://github.com/your-username/image-resizer-tool.git
    cd image-resizer-tool
    ```

2. **Set up a virtual environment:**
    ```
    python -m venv image-resizer-tool
    # Activate environment (Windows)
    image-resizer-tool\Scripts\activate
    # Or (Linux/Mac)
    source image-resizer-tool/bin/activate
    ```

3. **Install dependencies:**
    ```
    pip install flask pillow
    ```

4. **Start the application:**
    ```
    python app.py
    ```

5. **Open in your browser:**  
    [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

## 🖼️ How to Use

- On the homepage, click "Choose File" and select an image.
- Enter your desired Width and Height in pixels.
- Click "Resize Image."
- Your resized image will be downloaded automatically.

