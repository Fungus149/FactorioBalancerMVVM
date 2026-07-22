import dearpygui.dearpygui as dpg

from Models.Objects import ProcessNode

from Algorithms.AlgorithmsPositioning import Algorithms as Positioning
from Algorithms.AlgorithmsProcess import Algorithms as AProcess
from Database.Repository import Repository

class Viewmodel:
    def __init__(self, repo: Repository) -> None:
        self.algorithms:AProcess = AProcess(repo)
        self.posAlgorithms: Positioning = Positioning()
        self.maxX: int = 0
        self.maxY: int = 0

    def BuildTree(self, rootID: int) -> ProcessNode:
        self.algorithms.UpdateRawRecipeDataCashe(rootID)
        rootNode: ProcessNode = self.algorithms.CreateNode(rootID)
        self.algorithms.GrowProcessNode(rootNode)
        return rootNode

    def PositionTree(self, rootNode: ProcessNode) -> None:
        self.maxX: int = self.posAlgorithms.AssignX(rootNode)
        self.maxY: int = self.posAlgorithms.AssignY(rootNode, 0)
        shiftY: int = round((360 - (self.maxY - 20))/ 2)
        if shiftY<0:
            shiftY = 0
        self.maxY += shiftY
        self.posAlgorithms.Shift(rootNode, shiftY)

    def DrawConnections(self, node: ProcessNode):
        for child in node.children:
            x1: int = child.x + 180      # right edge of child
            y1: int = child.y + 10
            x2: int = node.x             # left edge of parent
            y2: int = node.y + 10
            midX: int = round((x1 + x2) / 2)

            dpg.draw_line(
                p1=(x1, y1),
                p2=(midX, y1),
                parent="processLines"
            )
            dpg.draw_line(
                p1=(midX, y1),
                p2=(midX, y2),
                parent="processLines"
            )
            dpg.draw_line(
                p1=(midX, y2),
                p2=(x2, y2),
                parent="processLines"
            )
            self.DrawConnections(child)
            
    def FindGraphSize(self, padding: int = 100) -> tuple[int, int]:
        return (self.maxX + padding, self.maxY + padding)

    def OnRecipeChanged(self):
        pass

    def Recalculate(self):
        pass

    # ChangeRate