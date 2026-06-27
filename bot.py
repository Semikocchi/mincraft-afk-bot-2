import time
import sys
from javascript import require, On
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading

# Minecraft kütüphanesini yükle
mineflayer = require('mineflayer')

# Sunucu Bilgileri
SERVER_IP = "Flyzonetr.aternos.me"
SERVER_PORT = 45501
BOT_NAME = "FlyzoneBOT"

# --- RENDER İÇİN SAHTE WEB SERVER ---
class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(b"Bot Aktif ve 7/24 Calisiyor!")

def run_web_server():
    # Render varsayılan olarak PORT çevre değişkenini arar veya 10000 portunu dinler
    server = HTTPServer(('0.0.0.0', 10000), SimpleHTTPRequestHandler)
    print("==> Sahte Web Sunucusu 10000 portunda baslatildi.")
    server.serve_forever()
# -------------------------------------

def start_bot():
    print(f"==> {BOT_NAME} sunucuya bağlanmaya çalışıyor: {SERVER_IP}:{SERVER_PORT}")
    
    try:
        bot = mineflayer.createBot({
            'host': SERVER_IP,
            'port': SERVER_PORT,
            'username': BOT_NAME,
            'checkTimeoutInterval': 60000,
            'hideErrors': True
        })
    except Exception as e:
        print(f"Bağlantı hatası: {e}. 10 saniye içinde tekrar deneniyor...")
        time.sleep(10)
        start_bot()
        return

    @On(bot, 'spawn')
    def handle_spawn(this):
        print(f"==> BAŞARILI: {BOT_NAME} sunucuya giriş yaptı!")
        
        # Gelişmiş Anti-Kick Döngüsü: Her 30 saniyede bir zıplayıp eğilecek
        def anti_kick():
            while True:
                try:
                    bot.setControlState('jump', True)
                    time.sleep(0.2)
                    bot.setControlState('jump', False)
                    
                    time.sleep(0.5)
                    
                    bot.setControlState('sneak', True)
                    time.sleep(0.5)
                    bot.setControlState('sneak', False)
                    
                    print("[FlyzoneBOT] AFK kalmamak için zıpladı ve eğildi.")
                except:
                    break
                time.sleep(30)
                
        import threading
        threading.Thread(target=anti_kick, daemon=True).start()

    @On(bot, 'end')
    def handle_end(this, reason):
        print(f"==> Botun sunucuyla bağlantısı kesildi. Nedeni: {reason}")
        print("==> 15 saniye içinde yeniden bağlanılıyor...")
        time.sleep(15)
        start_bot()

    @On(bot, 'error')
    def handle_error(this, err):
        pass

if __name__ == "__main__":
    # Bot başlamadan önce sahte web sunucusunu arka planda ayağa kaldırıyoruz
    threading.Thread(target=run_web_server, daemon=True).start()
    
    # Minecraft botunu başlat
    start_bot()
    while True:
        time.sleep(1)
