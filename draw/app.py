from flask import Flask, render_template, Response, jsonify
import cv2
import mediapipe as mp
import numpy as np
from collections import deque

app = Flask(__name__)

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Drawing settings
drawing_color = (0, 255, 0)  # Green
drawing_thickness = 5
canvas = None
points = deque(maxlen=1024)
prev_point = None

# Camera
camera = cv2.VideoCapture(0)


def is_index_finger_up(hand_landmarks):
    """Check if index finger is up (drawing mode)"""
    index_tip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
    index_pip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_PIP]
    
    thumb_tip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
    thumb_ip = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_IP]
    
    middle_tip = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP]
    middle_pip = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_PIP]
    
    # Index finger is up if tip is above PIP joint
    index_up = index_tip.y < index_pip.y
    # Middle finger is down
    middle_down = middle_tip.y > middle_pip.y
    
    return index_up and middle_down


def generate_frames():
    global canvas, prev_point
    
    while True:
        success, frame = camera.read()
        if not success:
            break
        
        # Flip the frame horizontally for a mirror view
        frame = cv2.flip(frame, 1)
        h, w, c = frame.shape
        
        # Initialize canvas if not exists
        if canvas is None:
            canvas = np.zeros((h, w, 3), dtype=np.uint8)
        
        # Convert to RGB for MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb_frame)
        
        # Process hand landmarks
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw hand landmarks
                mp_drawing.draw_landmarks(
                    frame, hand_landmarks, mp_hands.HAND_CONNECTIONS
                )
                
                # Get index finger tip position
                index_tip = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
                x = int(index_tip.x * w)
                y = int(index_tip.y * h)
                
                # Check if index finger is up (drawing mode)
                if is_index_finger_up(hand_landmarks):
                    # Draw on canvas
                    if prev_point is not None:
                        cv2.line(canvas, prev_point, (x, y), drawing_color, drawing_thickness)
                    prev_point = (x, y)
                    
                    # Show drawing indicator
                    cv2.circle(frame, (x, y), 10, drawing_color, -1)
                else:
                    prev_point = None
                    cv2.circle(frame, (x, y), 10, (0, 0, 255), 2)
        else:
            prev_point = None
        
        # Combine frame with canvas
        frame = cv2.addWeighted(frame, 1, canvas, 0.5, 0)
        
        # Add instructions
        cv2.putText(frame, "Index finger up to draw", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, "Press 'C' to clear", (10, 60), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Encode frame
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                   mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/clear', methods=['POST'])
def clear_canvas():
    global canvas
    if canvas is not None:
        canvas = np.zeros_like(canvas)
    return jsonify({'status': 'cleared'})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
