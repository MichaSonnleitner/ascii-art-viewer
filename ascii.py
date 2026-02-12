#!/usr/bin/env python3
from PIL import Image
import sys
import os
import time

# Bessere Zeichen mit mehr Kontrast
chars = ' .\'`^",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$'

def zeige_bild(pfad, breite=100, farbe=True):
    """Zeigt ein einzelnes Bild als ASCII"""
    img = Image.open(pfad)
    render_ascii(img, breite, farbe)

def render_ascii(img, breite, farbe):
    """Rendert ein PIL Image als ASCII (mit oder ohne Farbe)"""
    hoehe = int(breite * img.height / img.width * 0.4)
    
    img_farbe = img.resize((breite, hoehe))
    img_grau = img_farbe.convert('L')
    
    for y in range(hoehe):
        for x in range(breite):
            pixel = img_grau.getpixel((x, y))
            char = chars[pixel * len(chars) // 256]
            
            if farbe:
                r, g, b = img_farbe.getpixel((x, y))[:3]  # [:3] für RGBA
                print(f'\033[38;2;{r};{g};{b}m{char}\033[0m', end='')
            else:
                print(char, end='')
        print()

def vnc_stream(host, port, passwort, breite=100, farbe=True, fps=10):
    """Zeigt VNC-Stream live als ASCII"""
    try:
        from vncdotool import api
    except ImportError:
        print("ERROR: vncdotool nicht installiert!")
        print("Install: pip install vncdotool")
        sys.exit(1)
    
    client = api.connect(f"{host}::{port}", password=passwort)
    filename = "/dev/shm/vnc_screen.png"
    
    try:
        print(f"Verbinde zu VNC {host}:{port}...")
        print(f"Drücke Ctrl+C zum Beenden\n")
        time.sleep(1)
        
        while True:
            client.captureScreen(filename)
            img = Image.open(filename)
            
            os.system("clear")
            print(f"VNC Stream: {host}:{port} | FPS: {fps} | Breite: {breite} | Farbe: {farbe}")
            print("-" * breite)
            
            render_ascii(img, breite, farbe)
            
            time.sleep(1.0 / fps)
            
    except KeyboardInterrupt:
        print("\n\033[0m✓ Stream beendet.")
    finally:
        if os.path.exists(filename):
            os.remove(filename)

def zeige_hilfe():
    print("""
╔══════════════════════════════════════════════════════════════╗
║              ASCII Bild & VNC Stream Viewer                  ║
╚══════════════════════════════════════════════════════════════╝

📸 EINZELNES BILD ANZEIGEN:
   python3 ascii.py bild.jpg [breite] [--sw]
   
   Beispiele:
   python3 ascii.py foto.png                    # 100 Zeichen breit, Farbe
   python3 ascii.py foto.png 120                # 120 Zeichen breit
   python3 ascii.py foto.png 80 --sw            # Schwarz-Weiß

📺 VNC STREAM ANZEIGEN:
   python3 ascii.py --vnc <host> <port> <passwort> [optionen]
   
   Beispiele:
   python3 ascii.py --vnc localhost 5901 geheim
   python3 ascii.py --vnc 192.168.1.100 5900 pass --breite 120
   python3 ascii.py --vnc localhost 5901 test --fps 20 --sw
   
   Optionen:
   --breite <n>    Bildbreite in Zeichen (default: 100)
   --fps <n>       Bilder pro Sekunde (default: 10)
   --sw            Schwarz-Weiß Modus

🎨 FEATURES:
   • 24-bit True Color Support (RGB)
   • 70+ Zeichen für feine Details
   • Live VNC Streaming
   • RAM-basierter Screenshot (/dev/shm)
    """)

if __name__ == '__main__':
    # Keine Argumente = Hilfe
    if len(sys.argv) < 2:
        zeige_hilfe()
        sys.exit(1)
    
    # VNC Modus
    if sys.argv[1] == '--vnc':
        if len(sys.argv) < 5:
            print("ERROR: VNC braucht: --vnc <host> <port> <passwort>")
            zeige_hilfe()
            sys.exit(1)
        
        host = sys.argv[2]
        port = sys.argv[3]
        passwort = sys.argv[4]
        
        # Optionale Parameter parsen
        breite = 100
        fps = 10
        farbe = True
        
        i = 5
        while i < len(sys.argv):
            if sys.argv[i] == '--breite' and i+1 < len(sys.argv):
                breite = int(sys.argv[i+1])
                i += 2
            elif sys.argv[i] == '--fps' and i+1 < len(sys.argv):
                fps = int(sys.argv[i+1])
                i += 2
            elif sys.argv[i] == '--sw':
                farbe = False
                i += 1
            else:
                i += 1
        
        vnc_stream(host, port, passwort, breite, farbe, fps)
    
    # Bild-Modus
    else:
        bild = sys.argv[1]
        breite = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 100
        farbe = '--sw' not in sys.argv
        
        zeige_bild(bild, breite, farbe)
