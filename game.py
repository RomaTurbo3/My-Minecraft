from direct.showbase.ShowBase import ShowBase
from mapmanager import Mapmanager
from hero import Hero

class Game(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.land = Mapmanager()
        self.hero = Hero((10, 10, 2), self.land)
        
game = Game()
game.camLens.setFov(90)
game.land.loadLand('land2.txt')


game.run()
