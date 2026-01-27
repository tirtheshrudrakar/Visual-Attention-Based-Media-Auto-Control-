# Visual Attention Based Media Auto Control

## Features
- Auto pause when user looks away
- Auto resume when attention returns
- Works with any media (YouTube, VLC, etc.)
- No gestures, no UI, fully automatic

## How It Works
1. Webcam captures the video frames
2. The face landmarks are detected
3. Head direction or movement is analyzed
4. Attention is tracked with the time
5. The media is paused or resumed automatically 

## Technologies Used
- Python
- OpenCV
- MediaPipe
- PyAutoGUI

## Installation
pip install opencv-python mediapipe pyautogui.


## Project Overview: 

This project is a Computer Vision–based intelligent system that automatically controls media playback based on user attention.

Instead of using buttons, gestures, or UI controls, the system observes the user’s face through a webcam and detects whether the user is watching the screen or not.

If the user looks away for a few seconds , the media will pause automatically

If the user looks back at the screen , the media will resume automatically

This work with any media 

## Author:
Tirthesh Rudrakar.
(Btech in Artificial Intelligence and Data Science# Visual-Attention-Based-Media-Auto-Control)






