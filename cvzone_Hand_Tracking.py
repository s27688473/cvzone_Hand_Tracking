from cvzone.HandTrackingModule import HandDetector
import cv2
import math

cap = cv2.VideoCapture(0)

detector = HandDetector(staticMode=False, maxHands=2, modelComplexity=1, detectionCon=0.5, minTrackCon=0.5)

def calculate_distance(point1, point2):
    """計算兩個點之間的距離"""
    x1, y1 = point1
    x2, y2 = point2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

# 獲取顯示器的分辨率
screen_res = (1920, 1080)  # 預設分辨率，這裡可以根據你的顯示器修改
window_name = "HandTrackingModule"

# 設置全螢幕窗口
cv2.namedWindow(window_name, cv2.WND_PROP_FULLSCREEN)
cv2.setWindowProperty(window_name, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

while True:
    success, img = cap.read()
    if not success:
        print("Failed to capture image from camera.")
        break

    # 反轉影像
    img = cv2.flip(img, 1)

    # 偵測手部
    hands, img = detector.findHands(img, draw=False, flipType=True)

    if hands:
        for hand in hands:
            handType = hand["type"]
            lmList = hand["lmList"]
            fingers = detector.fingersUp(hand)

            # 標記食指的點
            if lmList:
                index_finger_tip = lmList[8]
                x, y = int(index_finger_tip[0]), int(index_finger_tip[1])
                cv2.circle(img, (x, y), 10, (0, 0, 255), cv2.FILLED)
            
            # 如果是右手，過濾掉中指
            if handType == "Right":
                fingers = [fingers[i] for i in range(len(fingers)) if i != 2]

            # 打印手指狀態（如果是右手，忽略中指）
            print(f'{handType} = {fingers.count(1)}', end="\n ")

            # 計算手指之間的距離
            if len(hands) > 1:
                other_hand = hands[1] if hand == hands[0] else hands[0]
                lmList_other = other_hand["lmList"]

                # 計算兩隻手指之間的距離
                point1 = lmList[8][0:2]
                point2 = lmList_other[8][0:2]
                distance = calculate_distance(point1, point2)
                print(f"Distance between fingers: {distance:.2f}")

    # 確保影像的大小與全螢幕大小一致
    img = cv2.resize(img, screen_res)

    # 顯示影像
    cv2.imshow(window_name, img)
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
