# 🎨 ASCII Art Viewer

Zeige Bilder und VNC-Streams als farbige ASCII-Art direkt im Terminal!



![Version](https://img.shields.io/badge/version-1.0-blue)




![Python](https://img.shields.io/badge/python-3.6%2B-brightgreen)




![License](https://img.shields.io/badge/license-MIT-green)



## ✨ Features

- 🖼️ **Einzelne Bilder** als ASCII-Art anzeigen
- 📺 **Live VNC-Streaming** im Terminal
- 🌈 **24-bit True Color** Support (16.7 Millionen Farben)
- ⚫ **Schwarz-Weiß Modus** für klassische ASCII-Art
- 🎯 **70+ ASCII-Zeichen** für maximalen Kontrast
- ⚡ **RAM-basiertes Caching** für optimale Performance
- 🎮 **Einstellbare FPS** für VNC-Streams

## 📋 Voraussetzungen

- Python 3.6 oder höher
- Terminal mit True Color Support (z.B. iTerm2, GNOME Terminal, Windows Terminal)

## 🔧 Installation

### 1. Repository klonen oder Script herunterladen

```bash
# Script herunterladen
wget https://example.com/ascii.py
chmod +x ascii.py
2. Abhängigkeiten installieren
# Basis (nur für Bilder)
pip install Pillow

# Mit VNC Support
pip install Pillow vncdotool
3. Fertig! 🎉
python3 ascii.py --help
🚀 Verwendung
📸 Einzelne Bilder anzeigen
# Standard (100 Zeichen breit, Farbe)
python3 ascii.py foto.jpg

# Benutzerdefinierte Breite
python3 ascii.py foto.jpg 120

# Schwarz-Weiß Modus
python3 ascii.py foto.jpg 80 --sw

# Große Bilder für Details
python3 ascii.py landschaft.png 200
📺 VNC Live-Stream
# Basis-Verbindung
python3 ascii.py --vnc localhost 5901 passwort

# Mit benutzerdefinierten Optionen
python3 ascii.py --vnc localhost 5901 passwort --breite 120 --fps 20

# Schwarz-Weiß für bessere Performance
python3 ascii.py --vnc 192.168.1.100 5900 geheim --sw

# Hohe FPS für flüssige Anzeige
python3 ascii.py --vnc localhost 5901 pass --fps 30 --breite 150
🎛️ Parameter
Allgemein
Parameter
Beschreibung
Standard
--sw
Schwarz-Weiß Modus
Farbe
Nur Bilder
Parameter
Beschreibung
Standard
<breite>
Bildbreite in Zeichen
100
Nur VNC
Parameter
Beschreibung
Standard
--breite <n>
Bildbreite in Zeichen
100
--fps <n>
Bilder pro Sekunde
10
📖 Beispiele
Porträt in hoher Auflösung
python3 ascii.py portrait.jpg 150
Raspberry Pi VNC überwachen
python3 ascii.py --vnc raspberrypi.local 5900 raspberry --fps 15
Screenshot als ASCII
import screenshot  # Screenshot nehmen
python3 ascii.py screenshot.png 200
In Datei umleiten
python3 ascii.py foto.jpg 100 > output.txt
🎨 ASCII-Zeichen
Das Script verwendet 70+ Zeichen für optimalen Kontrast:
.'^",:;Il!i><~+_-?][}{1)(|\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$
Von dunkel (Leerzeichen) bis hell ($).
🖥️ Terminal-Kompatibilität
✅ Funktioniert perfekt:
iTerm2 (macOS)
GNOME Terminal (Linux)
Konsole (KDE)
Windows Terminal
Alacritty
Hyper
⚠️ Eingeschränkt (nur 256 Farben):
macOS Terminal.app
Ältere Terminals
❌ Nicht unterstützt:
CMD (Windows, vor Windows 10)
Sehr alte Unix-Terminals
🔍 Troubleshooting
Keine Farben sichtbar?
# Terminal True Color Support testen
printf "\x1b[38;2;255;100;0mTRUECOLOR\x1b[0m\n"
Wenn "TRUECOLOR" orange erscheint → funktioniert!
VNC Verbindung schlägt fehl?
# Testen ob VNC Server läuft
telnet localhost 5901

# vncdotool manuell testen
vncdo -s localhost::5901 -p passwort type test
Bild wird nicht geladen?
# Pillow unterstützte Formate prüfen
python3 -c "from PIL import Image; print(Image.registered_extensions())"
Performance-Probleme bei VNC?
# FPS reduzieren
python3 ascii.py --vnc localhost 5901 pass --fps 5

# Breite reduzieren
python3 ascii.py --vnc localhost 5901 pass --breite 80

# Schwarz-Weiß für Speed
python3 ascii.py --vnc localhost 5901 pass --sw
🧪 Technische Details
Wie funktioniert es?
Bild laden: Pillow liest das Bild
Resize: Skalierung auf Terminal-Breite (Höhe = Breite × 0.4)
Helligkeit: Graustufen-Conversion für Zeichen-Auswahl
Farbe: RGB-Werte werden zu ANSI Escape Codes
Rendering: Zeichen mit Farbe ausgeben
VNC Stream Flow
VNC Server → Screenshot → /dev/shm/vnc_screen.png → PIL Image → ASCII Render → Terminal
     ↑                                                                              |
     └──────────────────────────────────── Loop (10 FPS) ──────────────────────────┘
ANSI Color Codes
\033[38;2;{r};{g};{b}m  # 24-bit Farbe setzen
\033[0m                  # Reset
🤝 Beitragen
Contributions sind willkommen!
Ideen für Features:
[ ] Video-Datei Support
[ ] GIF-Animation abspielen
[ ] SSH/Remote Bilder anzeigen
[ ] Filter (Blur, Sharpen, etc.)
[ ] Mehrere VNC-Streams gleichzeitig
[ ] Export als HTML mit CSS
📝 Changelog
v1.0 (2026-02-12)
✨ Initiales Release
🎨 True Color Support
📺 VNC Streaming
🖼️ Statische Bilder
📄 Lizenz
MIT License - frei verwendbar für private und kommerzielle Projekte
👨‍💻 Credits
ASCII Art Algorithmus inspiriert von klassischen Image-to-ASCII Convertern
VNC Support via vncdotool
Image Processing via Pillow
🌟 Support
Gefällt dir das Projekt? Gib einen ⭐ auf GitHub!


Made with ❤️ and lots of ASCII characters
