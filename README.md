# MediaPipe Social Media Control

A gesture-based social media control system using MediaPipe for hand tracking and gesture recognition. This project allows users to control social media interactions through hand gestures captured via webcam.

## Features

- Real-time hand tracking using MediaPipe
- Gesture recognition (like/dislike gestures)
- WebSocket-based real-time communication
- Django REST API backend for gesture logging
- Dashboard for visualizing gesture data
- Chrome extension for integration

## Tech Stack

- **AI/ML**: MediaPipe, TensorFlow, OpenCV, NumPy, scikit-learn
- **Backend**: Django, Django REST Framework, WebSockets
- **Frontend**: Streamlit Dashboard
- **Automation**: PyAutoGUI
- **Communication**: WebSockets, REST API

## Project Structure

```
MediaPipe_Socal_Midea_Control/
├── ai_engine/              # MediaPipe hand tracking and gesture recognition
│   ├── hand_tracker.py     # Hand tracking logic
│   ├── main.py            # Main AI engine
│   └── websocket_server.py # WebSocket server
├── backend_system/         # Django backend
│   ├── backend_system/     # Django project settings
│   └── gesture_api/        # REST API for gesture logging
├── dashboard/              # Streamlit dashboard
├── chrome_extension/      # Chrome extension
└── requirements.txt        # Python dependencies
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Bishwaprotapi/MediaPipe_Socal_Midea_Control.git
cd MediaPipe_Socal_Midea_Control
```

2. Create virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Start the Django backend:
```bash
cd backend_system
python manage.py runserver
```

2. Start the AI engine:
```bash
cd ai_engine
python main.py
```

3. Start the dashboard:
```bash
cd dashboard
streamlit run app.py
```

## Author

**Bishwaprotap Ray**

- **Role**: Software Developer Intern | AI & Machine Learning Engineer
- **Education**: B.Sc. in Computer Science & Engineering (International University of Business Agriculture and Technology)
- **Specialization**: AI, Machine Learning, LLM, FastAPI, Voice Assistant Development
- **Location**: Dhaka, Bangladesh
- **Mobile**: +8801788974534
- **Email**: baburay214@gmail.com
- **LinkedIn**: https://www.linkedin.com/in/bishwaprotap-ray/
- **GitHub**: https://github.com/Bishwaprotapi

## License

This project is licensed under the MIT License.
