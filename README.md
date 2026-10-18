# Sonar Arduino

Radar de curto alcance feito com Arduino. Um sensor ultrassônico montado num servo motor varre de 0° a 180°, e uma interface em Python desenha em tempo real o feixe e os objetos detectados. Quando algo chega a menos de 20 cm, o buzzer apita.

## Como funciona
1. O Arduino gira o servo de 2 em 2 graus, de 0° a 180° e de volta.
2. A cada posição, mede a distância com o sensor HC-SR04 e envia pela porta serial uma linha no formato `angulo,distancia` (ex: `90,25`).
3. O programa em Python lê a serial, move a linha verde do radar até o ângulo atual e marca em vermelho os objetos a menos de 30 cm.

## Componentes
| Componente | Quantidade |
|---|---|
| Arduino Uno (ou compatível) | 1 |
| Sensor ultrassônico HC-SR04 | 1 |
| Micro servo SG90 | 1 |
| Buzzer ou alto-falante pequeno | 1 |
| Protoboard e jumpers | — |

## Ligações
| Componente | Pino do Arduino |
|---|---|
| HC-SR04 TRIG | 9 |
| HC-SR04 ECHO | 10 |
| Servo (sinal) | 6 |
| Buzzer (+) | 11 |
| VCC do sensor e do servo | 5V |
| GND de todos | GND |

## Como rodar
1. Abra `radar.ino` na Arduino IDE e envie para a placa.
2. Instale a dependência do Python:
   ```bash
   pip install -r requirements.txt
   ```
3. Em `radae.py`, ajuste a porta serial na variável `PORTA_ARUDINO` (`COM4` no Windows, algo como `/dev/ttyUSB0` no Linux ou `/dev/cu.usbmodem…` no Mac).
4. Feche o Monitor Serial da Arduino IDE, porque ele ocupa a porta, e rode:
   ```bash
   python radae.py
   ```

## Arquivos
```
radar.ino          código do Arduino: servo, sensor, buzzer e envio pela serial
radae.py           interface gráfica do radar (Tkinter + pySerial)
requirements.txt   dependências do Python
```

## Detalhes
- A comunicação serial usa 9600 baud nos dois lados.
- O Arduino limita as leituras a 40 cm para o desenho não estourar, e a interface só marca objetos abaixo de 30 cm.
- Cada ponto vermelho some depois de meio segundo, como o rastro de um radar de verdade.

## Ideias para evoluir
- Mostrar a distância em centímetros ao lado de cada ponto.
- Deixar o alcance e a porta serial configuráveis pela interface.
- Gravar as leituras em CSV para análise posterior.
