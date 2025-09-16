"""
Automatic Slide Screenshot App
Monitors screen for changes and captures screenshots when slides change in Teams meetings
"""
import time
import sys
import keyboard
import threading
from screenshot_capture import ScreenshotCapture

class SlideScreenshotApp:
    def __init__(self, check_interval=2, similarity_threshold=0.95):
        """
        Initialize the slide screenshot app
        
        Args:
            check_interval (int): Seconds between screenshot checks
            similarity_threshold (float): Sensitivity for detecting changes (0.8-0.99)
        """
        self.check_interval = check_interval
        self.capture_system = ScreenshotCapture(similarity_threshold=similarity_threshold)
        self.running = False
        self.screenshots_taken = 0
        
    def start_monitoring(self):
        """Start monitoring for slide changes"""
        self.running = True
        print("🎯 Slide Screenshot App Started!")
        print("📸 Monitoring for slide changes...")
        print("⚡ Press 'q' to stop or Ctrl+C to exit")
        print("-" * 50)
        
        try:
            while self.running:
                # Check for slide change and capture if needed
                filepath = self.capture_system.capture_if_changed()
                
                if filepath:
                    self.screenshots_taken += 1
                    print(f"📸 Screenshot {self.screenshots_taken}: {filepath}")
                else:
                    # Show a simple progress indicator
                    print(".", end="", flush=True)
                
                # Check for quit key
                if keyboard.is_pressed('q'):
                    print("\n🛑 Stopping screenshot monitoring...")
                    break
                    
                time.sleep(self.check_interval)
                
        except KeyboardInterrupt:
            print("\n🛑 Interrupted by user")
        except Exception as e:
            print(f"\n❌ Error: {e}")
        finally:
            self.stop_monitoring()
    
    def stop_monitoring(self):
        """Stop the monitoring process"""
        self.running = False
        print(f"\n✅ Session complete! Captured {self.screenshots_taken} screenshots")
        print(f"📁 Screenshots saved in: {self.capture_system.screenshots_dir}/")
    
    def test_screenshot(self):
        """Take a test screenshot to verify functionality"""
        print("📸 Taking test screenshot...")
        screenshot = self.capture_system.take_screenshot()
        filepath = self.capture_system.save_screenshot(screenshot, "test_screenshot.png")
        print(f"✅ Test screenshot saved: {filepath}")

def main():
    """Main function to run the app"""
    print("🎯 Automatic Slide Screenshot App")
    print("=" * 40)
    
    # Configuration
    CHECK_INTERVAL = 3  # seconds between checks
    SIMILARITY_THRESHOLD = 0.92  # sensitivity (0.8-0.99, higher = more sensitive)
    
    app = SlideScreenshotApp(
        check_interval=CHECK_INTERVAL,
        similarity_threshold=SIMILARITY_THRESHOLD
    )
    
    # Show menu
    while True:
        print("\nChoose an option:")
        print("1. Start monitoring slides")
        print("2. Take test screenshot")
        print("3. Exit")
        
        choice = input("Enter choice (1-3): ").strip()
        
        if choice == '1':
            app.start_monitoring()
        elif choice == '2':
            app.test_screenshot()
        elif choice == '3':
            print("👋 Goodbye!")
            sys.exit(0)
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()