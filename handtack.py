import cv2
import cvzone
from cvzone.HandTrackingModule import HandDetector
import numpy as np

def main():
    # Initialize video capture
    cap = cv2.VideoCapture(0)
    
    # Initialize hand detector
    detector = HandDetector(detectionCon=0.8, maxHands=1)
    
    # Initialize finger counter
    finger_count = 0
    
    # Colors for UI
    primary_color = (255, 255, 255)  # White
    accent_color = (0, 255, 0)       # Green
    background_color = (50, 50, 50)  # Dark gray
    
    print("Hand Tracking Finger Counter Started!")
    print("Press 'q' to quit")
    
    while True:
        # Read frame from camera
        success, img = cap.read()
        if not success:
            print("Failed to grab frame")
            break
            
        # Flip the image horizontally for a later selfie-view display
        img = cv2.flip(img, 1)
        
        # Find hands in the image
        hands, img = detector.findHands(img, draw=True)
        
        # Process hand detection
        if hands:
            hand = hands[0]  # Get the first hand
            landmarks = hand["lmList"]  # List of 21 landmark points
            
            if landmarks:
                # Get finger tip and pip (middle joint) positions
                # Thumb
                thumb_tip = landmarks[4]
                thumb_pip = landmarks[3]
                
                # Index finger
                index_tip = landmarks[8]
                index_pip = landmarks[6]
                
                # Middle finger
                middle_tip = landmarks[12]
                middle_pip = landmarks[10]
                
                # Ring finger
                ring_tip = landmarks[16]
                ring_pip = landmarks[14]
                
                # Pinky finger
                pinky_tip = landmarks[20]
                pinky_pip = landmarks[18]
                
                # Count fingers based on tip vs pip positions
                fingers = []
                
                # Thumb (check if it's extended to the left or right)
                if hand["type"] == "Right":
                    # For right hand, thumb extended if tip is to the right of pip
                    if thumb_tip[0] > thumb_pip[0]:
                        fingers.append(1)
                    else:
                        fingers.append(0)
                else:
                    # For left hand, thumb extended if tip is to the left of pip
                    if thumb_tip[0] < thumb_pip[0]:
                        fingers.append(1)
                    else:
                        fingers.append(0)
                
                # Other fingers (extended if tip is above pip)
                if index_tip[1] < index_pip[1]:
                    fingers.append(1)
                else:
                    fingers.append(0)
                    
                if middle_tip[1] < middle_pip[1]:
                    fingers.append(1)
                else:
                    fingers.append(0)
                    
                if ring_tip[1] < ring_pip[1]:
                    fingers.append(1)
                else:
                    fingers.append(0)
                    
                if pinky_tip[1] < pinky_pip[1]:
                    fingers.append(1)
                else:
                    fingers.append(0)
                
                # Count total fingers
                finger_count = sum(fingers)
                
                # Draw finger count on each finger tip
                finger_names = ["Thumb", "Index", "Middle", "Ring", "Pinky"]
                finger_tips = [thumb_tip, index_tip, middle_tip, ring_tip, pinky_tip]
                
                for i, (name, tip, is_extended) in enumerate(zip(finger_names, finger_tips, fingers)):
                    color = accent_color if is_extended else (100, 100, 100)
                    cv2.circle(img, (tip[0], tip[1]), 15, color, -1)
                    cv2.putText(img, str(is_extended), (tip[0]-5, tip[1]+5), 
                              cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
        
        # Create a modern UI overlay
        # Main display area
        cv2.rectangle(img, (20, 20), (300, 150), background_color, -1)
        cv2.rectangle(img, (20, 20), (300, 150), primary_color, 2)
        
        # Title
        cv2.putText(img, "FINGER COUNTER", (30, 45), 
                   cv2.FONT_HERSHEY_DUPLEX, 0.8, primary_color, 2)
        
        # Finger count display
        cv2.putText(img, f"Count: {finger_count}", (30, 80), 
                   cv2.FONT_HERSHEY_DUPLEX, 1.2, accent_color, 2)
        
        # Status indicator
        status = "Hand Detected" if hands else "No Hand"
        status_color = accent_color if hands else (100, 100, 100)
        cv2.putText(img, status, (30, 110), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, status_color, 1)
        
        # Instructions
        cv2.putText(img, "Press 'q' to quit", (30, 140), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (150, 150, 150), 1)
        
        # Display the image
        cv2.imshow("Hand Tracking Finger Counter", img)
        
        # Break loop on 'q' press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # Clean up
    cap.release()
    cv2.destroyAllWindows()
    print("Hand tracking stopped!")

if __name__ == "__main__":
    main()
