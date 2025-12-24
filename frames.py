import cv2

def get_frames(video_path):
    """Simple script to display video frames with basic controls"""

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Could not open video.")
        exit()

    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cv2.namedWindow("Video", cv2.WINDOW_NORMAL)
    cv2.setWindowProperty("Video", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

    paused = False

    while True:
        if not paused:
            ret, frame = cap.read()
            if not ret:
                break

            frame_number = int(cap.get(cv2.CAP_PROP_POS_FRAMES))
            cv2.putText(frame, f"Frame: {frame_number}", (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.imshow("Video", frame)

        key = cv2.waitKey(30) & 0xFF

        if key == ord('q'):
            break
        elif key == ord('p'):
            paused = not paused
        elif key == ord('a'):
            current_frame = int(cap.get(cv2.CAP_PROP_POS_FRAMES))
            new_frame = max(current_frame - int(fps * 5), 0)
            cap.set(cv2.CAP_PROP_POS_FRAMES, new_frame)
        elif key == ord('d'):
            current_frame = int(cap.get(cv2.CAP_PROP_POS_FRAMES))
            new_frame = min(current_frame + int(fps * 5), total_frames-1)
            cap.set(cv2.CAP_PROP_POS_FRAMES, new_frame)

    cap.release()
    cv2.destroyAllWindows()