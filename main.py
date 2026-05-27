import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
import os

class KisaYolUygulamasi(App):
    def build(self):
        # Butonları alt alta dizmek için dikey bir düzen oluşturuyoruz
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)

        # Minecraft Butonu
        btn_minecraft = Button(
            text="MINECRAFT AÇ", 
            font_size='24sp',
            background_color=(0.1, 0.6, 0.2, 1) # Yeşil renk
        )
        btn_minecraft.bind(on_press=self.minecraft_ac)
        layout.add_widget(btn_minecraft)

        # Hay Day Butonu
        btn_hayday = Button(
            text="HAY DAY AÇ", 
            font_size='24sp',
            background_color=(0.9, 0.5, 0.1, 1) # Turuncu/Kahve tonu
        )
        btn_hayday.bind(on_press=self.hayday_ac)
        layout.add_widget(btn_hayday)

        return layout

    def minecraft_ac(self, instance):
        # Android cihazda Minecraft'ı başlatan komut
        os.system("am start -n com.mojang.minecraftpe/com.mojang.minecraftpe.MainActivity")

    def hayday_ac(self, instance):
        # Android cihazda Hay Day'i başlatan komut
        os.system("am start -n com.supercell.hayday/.HayDayActivity")

if __name__ == '__main__':
    KisaYolUygulamasi().run()
  
