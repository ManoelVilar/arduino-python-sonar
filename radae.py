import serial
import tkinter as tk
import math
import sys

# --- CONFIGURAÇÃO ---
PORTA_ARUDINO = 'COM4' 
# --------------------

try:
    ser = serial.Serial(PORTA_ARUDINO, 9600, timeout=1)
    print(f"Conectado com sucesso na {PORTA_ARUDINO}")
except Exception as e:
    print(f"\nERRO DE CONEXÃO: {e}")
    sys.exit()

class SonarInterface:
    def __init__(self, root):
        self.root = root
        self.root.title("Radar Sonar")
        
        self.canvas = tk.Canvas(root, width=600, height=350, bg="black")
        self.canvas.pack()
        
        self.desenhar_fundo()
        self.linha_radar = self.canvas.create_line(300, 330, 300, 30, fill="green", width=2)
        self.atualizar_radar()

    def desenhar_fundo(self):
        for i in range(1, 4):
            r = i * 100
            self.canvas.create_oval(300-r, 330-r, 300+r, 330+r, outline="darkgreen")
        for a in range(0, 181, 45):
            rad = math.radians(a)
            x = 300 + 300 * math.cos(math.pi - rad)
            y = 330 - 300 * math.sin(math.pi - rad)
            self.canvas.create_line(300, 330, x, y, fill="darkgreen")

    def atualizar_radar(self):
        if ser.in_waiting > 0:
            try:
                linha = ser.readline().decode('utf-8').strip()
                if "," in linha:
                    angulo, distancia = map(int, linha.split(","))
                    rad = math.radians(angulo)
                    x = 300 + 280 * math.cos(math.pi - rad)
                    y = 330 - 280 * math.sin(math.pi - rad)
                    self.canvas.coords(self.linha_radar, 300, 330, x, y)
                    
                    if 0 < distancia < 30:
                        dist_px = (distancia / 30) * 280
                        px = 300 + dist_px * math.cos(math.pi - rad)
                        py = 330 - dist_px * math.sin(math.pi - rad)
                        ponto = self.canvas.create_oval(px-3, py-3, px+3, py+3, fill="red", outline="red")
                        self.root.after(500, lambda: self.canvas.delete(ponto))
            except:
                pass
        self.root.after(20, self.atualizar_radar)

# Inicialização da Interface
root = tk.Tk()
app = SonarInterface(root)
root.mainloop()