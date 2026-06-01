import pickle

class Mapmanager():
    def __init__(self):
        self.model = 'block.egg'
        self.texture = 'block.png'
        self.color = [(.2, .2, .35, 1), (.45, .45, .2, 1), (.2, .35, .2, 1)]
        self.startNew()
        self.addBlock((0, 10, 0))
    
    def addBlock(self, position):
        self.block = loader.loadModel(self.model)
        self.block.setTexture(loader.loadTexture(self.texture))
        self.block.setPos(position)
        self.block.setColor(self.color[min(2, position[2])])
        self.block.reparentTo(self.land)
        self.block.setTag('at', str(position))

    def startNew(self):
        self.land = render.attachNewNode('Land')

    def clear(self):
        self.land.removeNode()
        self.startNew()
    
    def loadLand(self, filename):
        self.clear()
        with open(filename) as file:
            y = 0
            for line in file:
                x = 0
                line = line.split(' ')
                for z in line:
                    for z0 in range(int(z)+1):
                        block = self.addBlock((x, y, z0))
                    x += 1
                y += 1
    
    def saveMap(self):
        blocks = self.land.getChildren()
        with open('my_map.dat', 'wb') as fout:
            pickle.dump(len(blocks), fout)
            for block in blocks:
                x, y, z = block.getPos()
                x, y, z = int(x), int(y), int(z)
                pickle.dump((x, y, z), fout)
                

    def loadMap(self):
        self.clear()
        with open('my_map.dat', 'rb') as fin:
            lenght = pickle.load(fin)
            for i in range(lenght):
                pos = pickle.load(fin)
                self.addBlock(pos)
                

    def isEmpty(self,pos):
        blocks = self.findBlocks(pos)
        if blocks:
            return False
        else:
            return True

    def findBlocks(self, pos):
        return self.land.findAllMatches('=at=' + str(pos))

    def findHighestEmpty(self, pos):
        x, y, z =pos
        z = 1
        while not self.isEmpty((x, y, z)):
            z += 1
        return (x, y, z)