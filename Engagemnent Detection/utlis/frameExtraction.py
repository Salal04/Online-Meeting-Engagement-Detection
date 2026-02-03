import cv2
import os

def getFrameSpeedy(video_path, noOfFrames=60):
    allframes = []
    cap = cv2.VideoCapture(video_path)

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    jump = max(1, total_frames // noOfFrames)

    idx = 0
    frame_id = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_id % jump == 0:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            allframes.append(frame)

        frame_id += 1

        if len(allframes) >= noOfFrames:
            break

    cap.release()
    print("Total Frames Speedy:", total_frames)
    print("Extracted Frames Speedy:", len(allframes))
    return allframes



def saveFrames(frames, output_dir="saved_frames"):
    os.makedirs(output_dir, exist_ok=True)

    for i, frame in enumerate(frames):
        filename = os.path.join(output_dir, f"frame_{i:03d}.jpg")
        cv2.imwrite(filename, frame)

    print(f"Saved {len(frames)} frames in '{output_dir}'")
