## @brief Bouton d'action paramétrable pour l'interface (cite: 148).
#  @details Utilisé pour valider une réponse, réinitialiser une scène ou lancer un jeu.
class ActionButton:
    ## @brief Initialise le bouton avec son texte et son action.
    #  @param text Texte affiché sur le bouton.
    #  @param callback Fonction exécutée au clic.
    #  @param color Couleur du bouton (format Quasar/NiceGUI).
    def __init__(self, text, callback, color='primary'):
        self.text = text
        self.callback = callback
        self.color = color

    ## @brief Construit le bouton dans l'interface.
    #  @return L'objet bouton de NiceGUI.
    def build(self):
        return ui.button(self.text, on_click=self.callback).props(f'color={self.color}')