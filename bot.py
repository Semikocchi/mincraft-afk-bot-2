import time
import sys
from javascript import require, On

# Minecraft kütüphanesini yükle
mineflayer = require('mineflayer')

# Sunucu Bilgileri
SERVER_IP = "Flyzonetr.aternos.me"
SERVER_PORT = 45501
BOT_NAME = "FlyzoneBOT"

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
                    # 1. Önce Zıpla
                    bot.setControlState('jump', True)
                    time.sleep(0.2)
                    bot.setControlState('jump', False)
                    
                    # Havada veya yere düştüğünde biraz bekle
                    time.sleep(0.5)
                    
                    # 2. Sonra Eğil (Sneak)
                    bot.setControlState('sneak', True)
                    time.sleep(0.5)
                    bot.setControlState('sneak', False)
                    
                    print("[FlyzoneBOT] AFK kalmamak için zıpladı ve eğildi.")
                except:
                    break
                time.sleep(30) # 30 saniyede bir bu kombini tekrarla
                
        # Arka planda döngüyü başlat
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
    start_bot()
    while True:
        time.sleep(1)
