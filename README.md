# Real-Time Text Reader with Python and OpenCV

![Live Text Reader in action](https://viettelai.vn/_backend/storage/images/Qnl6tfCvbqbpuHXgjb9SHCCSa09IAXICP8z0AxE5.jpg) 

This project is a Python script that uses your webcam to perform real-time Optical Character Recognition (OCR). It captures video, detects text in the feed, and draws bounding boxes around the recognized words.

---

## Features

-   **Live Video Feed**: Opens your default webcam to capture video.
-   **Real-Time OCR**: Uses Google's Tesseract engine via `pytesseract` to recognize text in each frame.
-   **Text Highlighting**: Draws green rectangles around words with a confidence score above 60%.
-   **Console Output**: Prints the detected text and its confidence score to the console.

---

## Prerequisites

Before you can run this script, you need to have Python and a few essential libraries and software installed on your system.

### 1. Python 3
Make sure you have Python 3.8 or newer installed. You can download it from [python.org](https://www.python.org/downloads/).

### 2. Tesseract-OCR Engine
`Pytesseract` is a wrapper for Google's Tesseract-OCR Engine. You **must** install the engine itself.
-   **Windows**: Download and run the installer from the [Tesseract at UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki) page.
-   **macOS**: `brew install tesseract`
-   **Linux (Debian/Ubuntu)**: `sudo apt update && sudo apt install tesseract-ocr`

**Important**: During installation on Windows, remember the installation path (e.g., `C:\Program Files\Tesseract-OCR`).

### 3. Python Libraries
Install the required Python packages using pip:
```bash
pip install opencv-python pytesseract
```

---

## Configuration

You must tell the Python script where to find the Tesseract executable on your system.

Open the Python script and find this line:
```python
# For Windows:
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```
**Edit the path** to match your Tesseract installation directory. For macOS or Linux, this is often not needed if Tesseract is in your system's PATH.

---

## Usage

1.  Clone this repository or download the Python script.
2.  Ensure all prerequisites and configurations are complete.
3.  Run the script from your terminal:
    ```bash
    python your_script_name.py
    ```
4.  A window will pop up showing your webcam feed.
5.  Point your camera at some text. Recognized words will be highlighted in green, and the text will be printed in your terminal.
6.  Press the **'q'** key on your keyboard while the camera window is active to quit the program.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
