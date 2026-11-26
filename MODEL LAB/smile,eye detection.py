import cv2

img = cv2.imread("face.jpg")

if img is None:
    print("Image not found")
    exit()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Load classifiers
face = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

eye = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_eye.xml"
)

smile = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_smile.xml"
)

# Detect face
faces = face.detectMultiScale(gray, 1.3, 5)

for x, y, w, h in faces:

    roi_gray = gray[y:y+h, x:x+w]
    roi_color = img[y:y+h, x:x+w]

    # Detect eyes
    eyes = eye.detectMultiScale(roi_gray, 1.3, 8)

    for a, b, c, d in eyes:
        cv2.rectangle(
            roi_color, (a, b), (a+c, b+d),
            (0, 255, 0), 2
        )

    # Detect smile only in lower face region
    lower_face = roi_gray[int(h*0.55):h, :]
    smiles = smile.detectMultiScale(
        lower_face, 1.8, 25,
        minSize=(25, 15)
    )

    for a, b, c, d in smiles:
        cv2.rectangle(
            roi_color,
            (a, int(h*0.55)+b),
            (a+c, int(h*0.55)+b+d),
            (0, 0, 255), 2
        )

cv2.imshow("Eye and Smile Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
