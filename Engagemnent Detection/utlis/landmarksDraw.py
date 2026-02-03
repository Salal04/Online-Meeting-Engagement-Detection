import matplotlib.pyplot as plt
import cv2
import mediapipe as mp


def PrintI(frames):
    for i, frame in enumerate(frames):
        frame /= 255.0
        plt.figure(figsize=(3,3))
        plt.imshow(frame)          # frame must be RGB
        plt.title(f"Frame {i}")
        plt.axis("off")
        plt.show()
        plt.close()


def plt_landmarks_one_by_one(frames, landmarks_batch):
    """
    frames          : list/array of images (N, H, W, 3) in BGR
    landmarks_batch : numpy array (N, 468, 3)
    """

    for i in range(len(frames)):
        plt.figure(figsize=(6,6))

        # BGR -> RGB
        plt.imshow(frames[i])
        plt.title(f"Frame {i}")
        plt.axis("off")

        landmarks = landmarks_batch[i]

        # agar zero nahi hain to draw karo
        if landmarks.any():
            h, w, _ = frames[i].shape
            xs = landmarks[:, 0] * w
            ys = landmarks[:, 1] * h
            plt.scatter(xs, ys, s=2, c='lime')

        plt.show()      # aik frame show hoga # ruk kar next pe jaaye


mp_face_mesh = mp.solutions.face_mesh

def draw_landmarks_batch(frames, landmarks_batch,
                         draw_points=True, draw_connections=True):
    """
    frames           : list/array of BGR images  (N, H, W, 3)
    landmarks_batch  : numpy array (N, 468, 3)
    return           : list of frames with drawn landmarks
    """

    drawn_frames = []

    for frame, landmarks in zip(frames, landmarks_batch):
        h, w, _ = frame.shape
        frame_drawn = frame.copy()

        # Skip if all zeros (no face case)
        if not landmarks.any():
            drawn_frames.append(frame_drawn)
            continue

        # Draw points
        if draw_points:
            for (x, y, _) in landmarks:
                cx, cy = int(x * w), int(y * h)
                cv2.circle(frame_drawn, (cx, cy), 1, (0, 255, 0), -1)

        # Draw mesh connections
        if draw_connections:
            for start, end in mp_face_mesh.FACEMESH_TESSELATION:
                x1, y1, _ = landmarks[start]
                x2, y2, _ = landmarks[end]

                p1 = (int(x1 * w), int(y1 * h))
                p2 = (int(x2 * w), int(y2 * h))

                cv2.line(frame_drawn, p1, p2, (255, 0, 0), 1)

        drawn_frames.append(frame_drawn)

    return drawn_frames
