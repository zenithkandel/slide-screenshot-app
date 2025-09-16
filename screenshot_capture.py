"""
Screenshot utility for capturing screen changes during presentations
"""
import os
import time
from datetime import datetime
from PIL import ImageGrab, Image
import cv2
import numpy as np

class ScreenshotCapture:
    def __init__(self, screenshots_dir="screenshots", similarity_threshold=0.95):
        """
        Initialize the screenshot capture system
        
        Args:
            screenshots_dir (str): Directory to save screenshots
            similarity_threshold (float): Threshold for detecting slide changes (0-1)
        """
        self.screenshots_dir = screenshots_dir
        self.similarity_threshold = similarity_threshold
        self.previous_screenshot = None
        
        # Create screenshots directory if it doesn't exist
        if not os.path.exists(self.screenshots_dir):
            os.makedirs(self.screenshots_dir)
            
    def take_screenshot(self):
        """Take a screenshot of the entire screen"""
        screenshot = ImageGrab.grab()
        return screenshot
    
    def save_screenshot(self, screenshot, filename=None):
        """Save screenshot to file"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"slide_{timestamp}.png"
        
        filepath = os.path.join(self.screenshots_dir, filename)
        screenshot.save(filepath)
        return filepath
    
    def convert_to_cv2(self, pil_image):
        """Convert PIL image to OpenCV format"""
        return cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
    
    def calculate_similarity(self, img1, img2):
        """
        Calculate similarity between two images using structural similarity
        Returns a value between 0 and 1 (1 = identical)
        """
        # Convert to grayscale
        gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
        gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
        
        # Resize to same dimensions if different
        if gray1.shape != gray2.shape:
            height = min(gray1.shape[0], gray2.shape[0])
            width = min(gray1.shape[1], gray2.shape[1])
            gray1 = cv2.resize(gray1, (width, height))
            gray2 = cv2.resize(gray2, (width, height))
        
        # Calculate structural similarity
        try:
            # Simple correlation coefficient method
            correlation = cv2.matchTemplate(gray1, gray2, cv2.TM_CCOEFF_NORMED)[0][0]
            return abs(correlation)
        except:
            # Fallback: pixel-wise comparison
            diff = cv2.absdiff(gray1, gray2)
            similarity = 1 - (np.sum(diff) / (gray1.shape[0] * gray1.shape[1] * 255))
            return max(0, similarity)
    
    def has_slide_changed(self, current_screenshot):
        """
        Check if the slide has changed by comparing with previous screenshot
        """
        if self.previous_screenshot is None:
            return True
            
        # Convert both images to OpenCV format
        current_cv = self.convert_to_cv2(current_screenshot)
        previous_cv = self.convert_to_cv2(self.previous_screenshot)
        
        # Calculate similarity
        similarity = self.calculate_similarity(current_cv, previous_cv)
        
        # Return True if similarity is below threshold (meaning change detected)
        return similarity < self.similarity_threshold
    
    def capture_if_changed(self):
        """
        Take a screenshot and save it only if the slide has changed
        Returns the filepath if saved, None otherwise
        """
        current_screenshot = self.take_screenshot()
        
        if self.has_slide_changed(current_screenshot):
            filepath = self.save_screenshot(current_screenshot)
            self.previous_screenshot = current_screenshot
            return filepath
        
        return None