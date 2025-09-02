import cv2
import pytesseract

# --- IMPORTANT ---
# Set the path to your Tesseract-OCR installation
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Initialize the camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

print("Camera started. Press 'q' in the camera window to quit.")

while True:
    # Capture a frame
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to capture frame.")
        break

    # Convert to grayscale and perform OCR
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    data = pytesseract.image_to_data(gray_frame, output_type=pytesseract.Output.DICT)
    
    # Loop through detected text
    n_boxes = len(data['level'])
    for i in range(n_boxes):
        if int(data['conf'][i]) > 60:
            (x, y, w, h) = (data['left'][i], data['top'][i], data['width'][i], data['height'][i])
            # Draw a rectangle around the text
            frame = cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            # Print detected text to the console
            detected_text = data['text'][i]
            print(f"Detected: '{detected_text}'")

    # Display the frame in a new window called "Live Text Reader"
    cv2.imshow('Live Text Reader', frame)

    # Wait for the 'q' key to be pressed to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Clean up
cap.release()
cv2.destroyAllWindows()
print("Camera released and windows closed.")
