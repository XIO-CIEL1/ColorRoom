## @brief Zone de visualisation de couleur.
#  @details Affiche une surface colorée pour représenter une cible ou un mélange.
class ColorBox:
    ## @brief Initialise la zone d'affichage.
    #  @param label Titre de la zone de couleur.
    def __init__(self, label="Couleur"):
        self.label = label
        self.box = None

    ## @brief Crée l'élément visuel dans l'IHM.
    def build(self):
        with ui.column():
            ui.label(self.label)
            self.box = ui.box().style('width: 100px; height: 100px; background-color: #000')

    ## @brief Met à jour la couleur de la zone.
    #  @param hex_color Code couleur au format hexadécimal (ex: #FF0000).
    def update(self, hex_color):
        self.box.style(f'background-color: {hex_color}')
