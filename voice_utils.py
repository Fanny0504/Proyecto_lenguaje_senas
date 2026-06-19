import pyttsx3
import threading
#no entiendo porque no funciona el español en windows, pero bueno, esto es lo que hay, si sabe como arreglarlo me, podria ayudae por favor, gracias.

class SpanishSpeaker:
    def __init__(self):
        self.enabled = True
        self.engine = pyttsx3.init()
        self._configure_voice()

    def _configure_voice(self):
        voices = self.engine.getProperty("voices")
        for voice in voices:
            info = (voice.name + " " + voice.id).lower()
            if "spanish" in info or "español" in info or "es-" in info or "sabina" in info or "helena" in info:
                self.engine.setProperty("voice", voice.id)
                break
        self.engine.setProperty("rate", 150)
        self.engine.setProperty("volume", 1.0)

    def toggle(self):
        self.enabled = not self.enabled
        return self.enabled

    def say(self, text):
        if not self.enabled or text.strip() == "":
            return
        def run():
            try:
                self.engine.say(text)
                self.engine.runAndWait()
            except Exception:
                pass
        threading.Thread(target=run, daemon=True).start()
