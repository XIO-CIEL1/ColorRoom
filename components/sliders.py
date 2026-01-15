## @brief Composant de type curseur pour le pilotage des LED.
#  @details Permet à l'apprenant d'ajuster l'intensité d'un type de LED spécifique (cite: 147).
class LEDSlider:
    ## @brief Constructeur du composant.
    #  @param label Nom de la LED affiché à l'écran.
    #  @param led_id Identifiant unique de la LED pour l'API (cite: 225).
    #  @param callback Fonction appelée lors du changement de valeur.
    def __init__(self, label, led_id, callback):
        self.label = label
        self.led_id = led_id
        self.callback = callback

    ## @brief Génère l'interface graphique du slider.
    #  @return L'objet slider de NiceGUI.
    def build(self):
        with ui.card():
            ui.label(self.label)
            return ui.slider(min=0, max=100, on_change=lambda e: self.callback(self.led_id, e.value))