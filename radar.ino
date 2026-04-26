#include <Servo.h>

const int trigPin = 9;     
const int echoPin = 10;    
const int servoPin = 6;    
const int pinoSpeaker = 11; 

Servo meuServo;

void setup() {
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(pinoSpeaker, OUTPUT);
  
  meuServo.attach(servoPin);
  
  // A velocidade precisa ser a mesma no Python (9600)
  Serial.begin(9600); 
}

void loop() {
  // Varredura de 0 a 180 graus
  for (int i = 0; i <= 180; i += 2) {
    meuServo.write(i);
    delay(30); 
    enviarDados(i);
  }
  // Varredura de 180 a 0 graus
  for (int i = 180; i >= 0; i -= 2) {
    meuServo.write(i);
    delay(30);
    enviarDados(i);
  }
}

void enviarDados(int angulo) {
  int distancia = calcularDistancia();
  
  // PROTOCOLO PARA O PYTHON (Não mude nada aqui!)
  Serial.print(angulo);
  Serial.print(",");
  Serial.println(distancia);

  // Alarme no Speaker se algo estiver perto (menos de 20cm)
  if (distancia > 0 && distancia < 20) {
    tone(pinoSpeaker, 1000, 20);
  } else {
    noTone(pinoSpeaker);
  }
}

int calcularDistancia() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  long duracao = pulseIn(echoPin, HIGH);
  int d = duracao * 0.034 / 2;
  if (d == 0 || d > 40) return 40; // Limita o alcance para o gráfico não bugar
  return d;
}