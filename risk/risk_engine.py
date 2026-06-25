from collections import deque

class RiskEngine:

    def __init__(self):
        self.buffer = deque(maxlen=10)

    def emotion_to_score(self, emotion):

        emotion = emotion.lower()

        mapping = {
            "happy": 0,
            "neutral": 20,
            "sad": 50,
            "angry": 80
        }

        return mapping.get(emotion, 20)

    def update(self, emotion):

        score = self.emotion_to_score(emotion)

        self.buffer.append(score)

        return self.get_risk()

    def get_risk(self):

        if len(self.buffer) == 0:
            return 0

        return sum(self.buffer) / len(self.buffer)


def risk_to_led(risk):

    if risk < 25:
        return 1

    elif risk < 50:
        return 2

    else:
        return 3