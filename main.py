import cv2

from config.settings import (
    CAMERA_INDEX,
    SERIAL_PORT,
    BAUD_RATE
)

from vision.camera import Camera
from vision.emotion_detector import EmotionDetector

from risk.risk_engine import (
    RiskEngine,
    risk_to_led
)

from communication.serial_sender import SerialSender


def main():

    camera = Camera(CAMERA_INDEX)

    detector = EmotionDetector()

    risk_engine = RiskEngine()

    serial_sender = SerialSender(
        SERIAL_PORT,
        BAUD_RATE
    )

    while True:

        frame = camera.get_frame()

        if frame is None:
            continue

        emotion = detector.detect(frame)

        risk = risk_engine.update(emotion)

        led_code = risk_to_led(risk)

        serial_sender.send(led_code)

        text = f"{emotion} | Risk: {risk:.1f}%"

        cv2.putText(
            frame,
            text,
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow(
            "Smart Driver Guardian",
            frame
        )

        key = cv2.waitKey(1)

        print(f"Emotion: {emotion} | Risk: {risk:.1f}% | LED: {led_code}")
        
        if key == 27:
            break

    serial_sender.close()

    camera.release()


if __name__ == "__main__":
    main()