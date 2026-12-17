class Mensch:
    _alter = 0
    _vorname = ""
    _nachname = ""
    _familienstand = ""

    @property
    def alter(self):
        return self._alter

    @property
    def vorname(self):
        return self._vorname

    @property
    def nachname(self):
        return self._nachname

    @property
    def familienstand(self):
        return self._familienstand

    @nachname.setter
    def nachname(self, value):
        self._nachname = value

    @vorname.setter
    def vorname(self, value):
        self._vorname = value

    @familienstand.setter
    def familienstand(self, value):
        self._familienstand = value

    def __init__(self, vorname, nachname, alter, familienstand):
        self._vorname = vorname
        self._nachname = nachname
        self._alter = alter
        self._familienstand = "ledig" 
