#define GREEN_LED 2
#define BLUE_LED 3
#define RED_LED 4

void setup()
{
  Serial.begin(9600);

  pinMode(GREEN_LED, OUTPUT);
  pinMode(BLUE_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);

  resetLEDs();
}

void resetLEDs()
{
  digitalWrite(GREEN_LED, HIGH);
  digitalWrite(BLUE_LED, HIGH);
  digitalWrite(RED_LED, HIGH);
}

void loop()
{
  if (Serial.available())
  {
    int led = Serial.readStringUntil('\n').toInt();

    resetLEDs();

    if (led == 1)
    {
      digitalWrite(GREEN_LED, LOW);
    }
    else if (led == 2)
    {
      digitalWrite(BLUE_LED, LOW);
    }
    else if (led == 3)
    {
      digitalWrite(RED_LED, LOW);
    }
  }
}
