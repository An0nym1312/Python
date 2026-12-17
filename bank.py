class Bank:
    _kontostand = 0
    _inhaber = ""

    @property
    def kontostand(self):
        return self._kontostand

    @property
    def inhaber(self):
        return self._inhaber

    inhaber.setter
    def inhaber(self, value):
        self._inhaber = value

    def __init__(self, inhaber, kontostand=0):
        self._inhaber = inhaber
        self._kontostand = kontostand