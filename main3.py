import cv2
import numpy as np

def apply_filter(image, ftype):
    """Apply a filter to image based on filter type."""
    img = image.copy()
    
    # Standardized all type checks to lowercase strings
    if ftype == 'red_tint':
        img[:, :, 1] = img[:, :, 0] = 0
    
    elif ftype == 'green_tint':
        img[:, :, 0] = img[:, :, 2] = 0

    elif ftype == 'blue_tint':
        img[:, :, 1] = img[:, :, 2] = 0

    elif ftype == 'sobel':  # Fixed typo from 'sodel'
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        sx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)  # Fixed variable overwrite
        sob = cv2.magnitude(sx, sy)
        sob_uint8 = cv2.convertScaleAbs(sob)
        img = cv2.cvtColor(sob_uint8, cv2.COLOR_GRAY2BGR)

    elif ftype == 'canny':
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # Fixed BAYER conversion constant
        can = cv2.Canny(gray, 100, 200)
        img = cv2.cvtColor(can, cv2.COLOR_GRAY2BGR)

    elif ftype == "cartoon":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # Added missing underscore
        gray = cv2.medianBlur(gray, 5)
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)
        color = cv2.bilateralFilter(image, 9, 300, 300)
        img = cv2.bitwise_and(color, color, mask=edges)
        
    return img

def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Cannot open camera")
        return

    ftype = "original"
    print("KEYS: r=RED, b=Blue, g=green, s=Sobel, c=Canny, t=Cartoon, q=Quit")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Can't receive frame")
            break
            
        out = apply_filter(frame, ftype)
        cv2.imshow("Filter Window", out)  # Fixed missing argument separating title and image
        
        key = cv2.waitKey(1) & 0xFF
        
        # Standardized strings to match lowercase logic
        if key == ord('r'):
            ftype = 'red_tint'
        elif key == ord('b'):
            ftype = 'blue_tint'
        elif key == ord('g'):
            ftype = 'green_tint'
        elif key == ord('s'):
            ftype = 'sobel'
        elif key == ord('c'):
            ftype = 'canny'
        elif key == ord('t'):
            ftype = 'cartoon'
        elif key == ord('q'):  # Added missing quit function
            break
            
    # Fixed indentation: cap.release() is now OUTSIDE the while loop execution block
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
