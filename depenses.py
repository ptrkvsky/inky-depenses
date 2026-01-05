from PIL import Image, ImageDraw, ImageFont
from plugins.base_plugin.base_plugin import BasePlugin


class Depenses(BasePlugin):
    def __init__(self, config):
        super().__init__(config)
        # Valeur par défaut ou récupérée depuis le plugin settings
        self.depense = int(self.config.get("montant", 150))

        # Charger une police safe, sinon None
        try:
            self.font = ImageFont.truetype(
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 96
            )
        except Exception:
            self.font = None

    def update(self):
        """Refresh toutes les 4h pour récupérer la valeur depuis endpoint."""
        pass

    def generate_image(self, settings, device_config):
        """Génère l'image pour l'affichage via l'interface web."""
        # Met à jour la valeur depuis les settings du form
        self.depense = int(settings.get("montant", self.depense))

        # Crée une image PIL pour Waveshare 4.26" (800x480, noir/blanc)
        img = Image.new("L", (800, 480), 255)  # Fond blanc
        draw = ImageDraw.Draw(img)

        text = f"{self.depense} €"

        # Centrer le texte avec police
        if self.font:
            bbox = draw.textbbox((0, 0), text, font=self.font)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
            x = (800 - tw) // 2
            y = (480 - th) // 2
            draw.text((x, y), text, font=self.font, fill=0)  # 0 = noir
        else:
            draw.text((400, 240), text, anchor="mm", fill=0)

        return img

    def draw(self, display):
        """Affiche directement sur le hardware Inky."""
        display.set_border(display.BLACK)
        display.clear()
        w, h = display.width, display.height
        text = f"{self.depense} €"

        if self.font:
            bbox = display.textbbox((0, 0), text, font=self.font)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
            x = (w - tw) // 2
            y = (h - th) // 2
            display.text(text, x, y, font=self.font, fill=0)
        else:
            display.text(text, w // 2, h // 2, anchor="mm")

        display.show()
