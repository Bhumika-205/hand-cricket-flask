# requirements - 
# mediapipe version -- 0.10.5
# python version -- 3.11.9 use this
# have a venv311 if not exists

# code - 

import time
import cv2           
import mediapipe as mp  #detects the hand and finger landmarks.

# ----------- SETUP -------------- 
mp_hands = mp.solutions.hands           #gives us access to Mediapipe’s HAND tracking model.
mp_draw = mp.solutions.drawing_utils    #helps draw dots and lines on the detected hand so you can visually see the landmarks.

# hands = mp_hands.Hands(
#     max_num_hands=1,
#     min_detection_confidence=0.6,
#     min_tracking_confidence=0.6
# )


def get_hand_number():
    
    hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.6,     #detection confidence → how sure model must be to detect a hand, 
    min_tracking_confidence=0.6       #tracking confidence → how stable tracking must stay
    )
    
    
    cap = cv2.VideoCapture(0)         # starts the webcam

    stable_value = None
    stable_start_time = None
    hold_duration = 2  # seconds to confirm

    while True:
        success, frame = cap.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)                    # flips camera
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)  # convert bgr(openCV) to rgb(mediapipe)

        results = hands.process(rgb)                  # finds hand, if exists- give landmarks, if not return nothing
        detected_number = None

        if results.multi_hand_landmarks:              # true

            hand_landmarks = results.multi_hand_landmarks[0]
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            lm = hand_landmarks.landmark              # 21 points

            # -------- GET HANDEDNESS --------
            hand_label = results.multi_handedness[0].classification[0].label  
            # Result: "Left" or "Right"


            # -------- FINGER STATE CHECK --------
            index_up  = lm[8].y  < lm[6].y
            middle_up = lm[12].y < lm[10].y
            ring_up   = lm[16].y < lm[14].y
            pinky_up  = lm[20].y < lm[18].y

            # ---- THUMB LOGIC FIX ----
            if hand_label == "Right":   # Normal rule
                thumb_up = lm[4].x < lm[3].x
            else:  # Left hand → reverse logic
                thumb_up = lm[4].x > lm[3].x


            pattern = (thumb_up, index_up, middle_up, ring_up, pinky_up)

            # --------- YOUR 1–10 MAPPING --------
            gesture_map = {
                (False, True, False, False, False): 1,
                (False, True, True, False, False): 2,
                (False, True, True, True, False): 3,
                (False, True, True, True, True): 4,
                (True,  True,  True,  True,  True): 5,
                (True,  False, False, False, False): 6,
                (True,  True,  False, False, False): 7,
                (True,  True,  True,  False, False): 8,
                (True,  True,  True,  True, False): 9,
                (False, False, False, False, False): 10
            }

            detected_number = gesture_map.get(pattern, None)

            # ------------- STABILITY CHECK -----------
            # When number changes → reset the timer.
            # When number stays same for 2 seconds → accept it and return.
            
            if detected_number is not None:
                if stable_value is None or detected_number != stable_value:
                    stable_value = detected_number
                    stable_start_time = time.time()
                else:
                    if time.time() - stable_start_time >= hold_duration:
                        cap.release()
                        cv2.destroyAllWindows()
                        print("\n✔ Confirmed:", stable_value)
                        return stable_value


            cv2.putText(frame, f"Detected: {detected_number}", (10, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

            cv2.putText(frame, f"Hand: {hand_label}", (10, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)

            cv2.putText(frame, "Hold steady to confirm...", (10,150),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,255), 2)


        cv2.imshow("1-10 Gesture Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    return None


if __name__ == "__main__":
    print("\nShow a gesture...")
    result = get_hand_number()
    print("\nFinal Detected:", result)