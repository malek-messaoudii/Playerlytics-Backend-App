import cv2
import numpy as np
import mediapipe as mp
from typing import List, Tuple, Dict

class BodyMeasurementEstimator:
    def __init__(self):
        """Initialize the MediaPipe Pose model"""
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=True,
            model_complexity=2,
            enable_segmentation=False,
            min_detection_confidence=0.5
        )
        self.measurements = {}
        
    def process_image(self, image_path: str) -> None:
        """Process the input image and detect body landmarks"""
        image = cv2.imread(image_path)
        if image is None: 
            raise ValueError(f"Could not read image from {image_path}")
            
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = self.pose.process(image_rgb)
        
        if not results.pose_landmarks:
            raise ValueError("No human detected in the image")
            
        self.landmarks = results.pose_landmarks.landmark
        self.image_height, self.image_width = image.shape[:2]
    
    def get_landmark_coords(self, landmark_idx: int) -> Tuple[float, float]:
        """Convert normalized landmark coordinates to pixel coordinates"""
        landmark = self.landmarks[landmark_idx]
        x = landmark.x * self.image_width
        y = landmark.y * self.image_height
        return (x, y)
    
    def calculate_pixel_distance(self, point1: Tuple[float, float], 
                                point2: Tuple[float, float]) -> float:
        """Calculate Euclidean distance between two points in pixels"""
        return np.sqrt((point2[0] - point1[0])**2 + (point2[1] - point1[1])**2)
    
    def estimate_measurements(self, reference_height_cm: float) -> Dict[str, float]:
        """
        Estimate body measurements based on detected landmarks.
        """
        if not hasattr(self, 'landmarks'):
            raise RuntimeError("Process an image first before estimating measurements")
            
        # Get key landmarks
        left_shoulder = self.get_landmark_coords(self.mp_pose.PoseLandmark.LEFT_SHOULDER.value)
        right_shoulder = self.get_landmark_coords(self.mp_pose.PoseLandmark.RIGHT_SHOULDER.value)
        left_hip = self.get_landmark_coords(self.mp_pose.PoseLandmark.LEFT_HIP.value)
        right_hip = self.get_landmark_coords(self.mp_pose.PoseLandmark.RIGHT_HIP.value)
        left_ankle = self.get_landmark_coords(self.mp_pose.PoseLandmark.LEFT_ANKLE.value)
        right_ankle = self.get_landmark_coords(self.mp_pose.PoseLandmark.RIGHT_ANKLE.value)
        left_wrist = self.get_landmark_coords(self.mp_pose.PoseLandmark.LEFT_WRIST.value)
        right_wrist = self.get_landmark_coords(self.mp_pose.PoseLandmark.RIGHT_WRIST.value)
        
        # Calculate height in pixels (approximate)
        head_top = self.get_landmark_coords(self.mp_pose.PoseLandmark.NOSE.value)
        height_px = abs(head_top[1] - (left_ankle[1] + right_ankle[1])/2)
        
        # Calculate pixel-to-cm ratio
        px_to_cm = reference_height_cm / height_px
        
        # Estimate measurements
        self.measurements = {
            'shoulder_width': self.calculate_pixel_distance(left_shoulder, right_shoulder) * px_to_cm,
            'chest_width': self.calculate_pixel_distance(left_shoulder, right_shoulder) * px_to_cm * 1.1,
            'waist_width': self.calculate_pixel_distance(left_hip, right_hip) * px_to_cm * 1.3,
            'arm_length': (self.calculate_pixel_distance(left_shoulder, left_wrist) + 
                          self.calculate_pixel_distance(right_shoulder, right_wrist)) / 2 * px_to_cm,
            'leg_length': (self.calculate_pixel_distance(left_hip, left_ankle) + 
                          self.calculate_pixel_distance(right_hip, right_ankle)) / 2 * px_to_cm
        }
        
        return self.measurements

