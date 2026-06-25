from deepface import DeepFace

class EmotionDetector:

    def detect(self, frame):

        try:
            result = DeepFace.analyze(
                frame,
                actions=["emotion"],
                enforce_detection=False
            )

            emotion = result[0]["dominant_emotion"]

            return emotion

        except Exception as e:

            print("Emotion Detection Error:", e)

            return "neutral"