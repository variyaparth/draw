# ✏️ Draw - Hand Tracking Drawing App

A web application that lets you draw in the air using your webcam and hand gestures! Built with Python, Flask, OpenCV, and MediaPipe.

## Features

- 🎨 Draw on screen using your index finger
- 📷 Real-time hand tracking using your webcam
- 🗑️ Clear canvas with one click
- 🎯 Visual feedback for drawing mode
- 💻 Simple and intuitive web interface

## How It Works

The app uses MediaPipe's hand tracking to detect your hand and fingers in real-time. When you raise your index finger (while keeping other fingers down), you enter drawing mode and can create drawings in the air!

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/draw.git
cd draw
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:
```bash
python app.py
```

2. Open your browser and go to:
```
http://localhost:5000
```

3. Allow camera access when prompted

4. Start drawing:
   - Raise your index finger to draw
   - Lower fingers or raise multiple fingers to stop drawing
   - Click "Clear Canvas" or press 'C' to erase

## Requirements

- Python 3.7+
- Webcam
- Good lighting for optimal hand detection

## Technologies Used

- **Flask** - Web framework
- **OpenCV** - Computer vision and image processing
- **MediaPipe** - Hand tracking and landmark detection
- **NumPy** - Numerical operations

## Tips for Best Results

- Use in a well-lit environment
- Keep your hand at a comfortable distance from the camera
- Make clear gestures with your index finger

## License

MIT License - feel free to use this project for learning and fun!

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## Author

Created with ❤️ for creative expression through technology
