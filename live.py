import cv2
import joblib
import serial
import time

# Configure serial port
serial_port = 'COM7'  # Change this to match your serial port
baud_rate = 9600
ser = serial.Serial(serial_port, baud_rate)

# Load the trained SVM model
svm_model = joblib.load('svm_model.joblib')

# Function to send servo angle command to Arduino
def set_servo_angle(angle):
    ser.write(f"{angle}\n".encode())
    time.sleep(0.1)  # Adjust this delay if needed to ensure the command is processed

# Function to classify the detected peanuts
def classify_peanut(roi):
    # Preprocess the region of interest (ROI)
    resized_roi = cv2.resize(roi, (224, 224))
    gray_roi = cv2.cvtColor(resized_roi, cv2.COLOR_BGR2GRAY)
    flattened_roi = gray_roi.flatten()
    # Classify the ROI using the SVM model
    predicted_label = svm_model.predict([flattened_roi])
    return predicted_label[0]  # Return the predicted label

# Open video stream
cap = cv2.VideoCapture(1)

while True:
    # Read frame from the video stream
    ret, frame = cap.read()
    if not ret:
        break
       
    # Convert frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect peanuts in the frame
    # (Implement your peanut detection algorithm here)
    peanuts = [(300,300, 60, 60)]  # Example: (x, y, width, height)
    
    # Loop through detected peanuts and classify them
    for (x, y, w, h) in peanuts:
        # Extract region of interest (ROI) containing the peanut
        roi = frame[y:y+h, x:x+w]
        # Classify the peanut
        label = classify_peanut(roi)
        print(label)
        if label == 0:
            set_servo_angle(180)  # Rotate servo if peanut is bad
            # time.sleep(0.1)  # Wait to ensure the servo has enough time to rotate
            set_servo_angle(0)   # Return servo to its original position
        
        # Set color based on classification
        color = (0, 255, 0) if label == 1 else (0, 0, 255)  # Green for good, red for bad
        # Draw rectangle around detected peanut
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
        # Display classification result
        cv2.putText(frame, "Good Peanut" if label == 1 else "Bad Peanut", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

    # Display the frame
    cv2.imshow('Peanut Classification', frame)
    
    # Break the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the video stream and close OpenCV windows
cap.release()
cv2.destroyAllWindows()
