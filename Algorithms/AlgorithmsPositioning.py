from Models.Objects import *

class Algorithms:
    def AssignY(self, node: ProcessNode, top: int) -> int:
        if not node.children:
            node.y = top + 40
            return top + 80

        current: int = top
        for child in node.children:
            current = self.AssignY(child, current)

        first = node.children[0].y
        last = node.children[-1].y
        node.y = round((first + last) / 2)
        return current
    
    def AssignX(self, node: ProcessNode, depth: int = 0, maxX: int = 0) -> int:
        node.x = depth * 250
        if node.x>maxX:
            maxX = node.x
        for child in node.children:
            maxX = self.AssignX(child, depth + 1, maxX)
        return maxX


    def Shift(self, node: ProcessNode, offset: int) -> None:
        node.y += offset

        for child in node.children:
            self.Shift(child, offset)

    # def GetLimits(self, node: ProcessNode, maxY: int = 0, maxX: int = 0) -> tuple[int,int]:
    #     if node.x>maxX:
    #         maxX = node.x

    #     if node.y>maxY:
    #         maxY = node.y

    #     for child in node.children:
    #         self.GetLimits(child, maxY, maxX)

    #     return (maxY,maxX)