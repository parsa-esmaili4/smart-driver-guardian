import serial
import time

class SerialSender:

    def __init__(
        self,
        port,
        baud_rate
    ):

        self.ser = serial.Serial(
            port,
            baud_rate
        )

        time.sleep(2)

    def send(self, risk):

        try:

            message = f"{risk}\n"

            self.ser.write(
                message.encode()
            )

        except Exception as e:

            print(
                "Serial Error:",
                e
            )

    def close(self):

        self.ser.close()