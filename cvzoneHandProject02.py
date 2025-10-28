from cvzone.HandTrackingModule import HandDetector
import cv2
import cvzone
import random
import time
import math

cap = cv2.VideoCapture(0)

detector = HandDetector(staticMode=False, maxHands=2, modelComplexity=1, detectionCon=0.5, minTrackCon=0.5)
f_image = cv2.imread('images/logo.png', cv2.IMREAD_UNCHANGED)
f_image = cv2.resize(f_image, (64, 64))

# 初始化上次更新圈圈的時間
last_circle_update = time.time()

# 存儲隨機生成的圈圈
circles = []
scoreRight = 0
scoreLeft = 0

def is_overlap(circle, point, radius):
    """手指頭位置是否與圓圈重疊"""
    circle_x, circle_y, circle_radius, _ = circle
    distance = math.sqrt((circle_x - point[0])**2 + (circle_y - point[1])**2)
    return distance < (circle_radius + radius)

while True:
    success, img = cap.read()
    if not success:
        continue
    
    # 水平翻轉影像，讓畫面像照鏡子一樣
    img = cv2.flip(img, 1)

    hands, img = detector.findHands(img, draw=False, flipType=False)

    if hands:
        hand1 = hands[0]
        lmList1 = hand1["lmList"]
        x8 = lmList1[8][0]
        y8 = lmList1[8][1]
        cvzone.overlayPNG(img, f_image, (x8, y8))
        center1 = hand1['center']
        handType1 = hand1["type"]
        fingers1 = detector.fingersUp(hand1)
        # print(f'{handType1}= {fingers1.count(1)}', end="\n ")
        if fingers1.count(1) > 0:  # 食指上翹
            for circle in circles:
                if is_overlap(circle, (x8, y8), 10):  # 假設手指半徑約10像素
                    circles.remove(circle)
                    scoreRight += rand_radius

        if len(hands) == 2:
            hand2 = hands[1]
            lmList2 = hand2["lmList"]
            x8a = lmList2[8][0]
            y8a = lmList2[8][1]
            cvzone.overlayPNG(img, f_image, (x8a, y8a))
            fingers2 = detector.fingersUp(hand2)
            if fingers2.count(1) > 0:  # 食指上翹
                for circle in circles:
                    if is_overlap(circle, (x8a, y8a), 10):  # 假設手指半徑約10像素
                        circles.remove(circle)
                        scoreLeft += rand_radius

    # 獲取當前時間
    current_time = time.time()

    # 如果距離上次更新已經超過1秒，生成新的隨機圈圈
    if current_time - last_circle_update >= 1:
        if len(circles) < 10:  # 只在圈圈數量少於10時新增
            rand_x = random.randint(0, img.shape[1])
            rand_y = random.randint(0, img.shape[0])
            rand_radius = random.randint(10, 50)
            rand_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
            circles.append((rand_x, rand_y, rand_radius, rand_color))
        last_circle_update = current_time  # 重置更新時間

    # 檢查食指是否與圈圈重疊，若有重疊則移除圈圈
    if hands and fingers1.count(1) > 0:  # 食指上翹
        for circle in circles:
            if is_overlap(circle, (x8, y8), 10):  # 假設手指半徑約10像素
                circles.remove(circle)

    # 繪製圈圈
    for (rand_x, rand_y, rand_radius, rand_color) in circles:
        cv2.circle(img, (rand_x, rand_y), rand_radius, rand_color, -1)

    cv2.putText(img, f"LeftHand : {scoreLeft}", (50,50), cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (0,0,0), 1, cv2.LINE_4)
    cv2.putText(img, f"RightHand : {scoreRight}", (400,50), cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (0,0,0), 1, cv2.LINE_4)

    cv2.imshow("HandTrackingModule", img)
    if cv2.waitKey(1) & 0xFF == 27:
        if scoreRight > scoreLeft:
            print('RightHand Player win!')
        else:
            print('LeftHand Player win!')
        break

cap.release()
cv2.destroyAllWindows()
