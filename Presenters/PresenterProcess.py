import dearpygui.dearpygui as dpg

from Models.Objects import ProcessNode

from Algorithms.AlgorithmsPositioning import Algorithms as APos
from Algorithms.AlgorithmsProcess import Algorithms as AProcess
from Algorithms.AlgorithmsRates import Algorithms as ARates
from Database.Repository import Repository

class Presenter:
    def __init__(self, repo: Repository) -> None:
        self.processAlgorithms:AProcess = AProcess(repo)
        self.posAlgorithms: APos = APos()
        self.ratesAlgorithms: ARates = ARates(repo)
        self.maxX: int = 0
        self.maxY: int = 0
        self.rootID: int = 0
        self.rootNode: ProcessNode

    def BuildTree(self, rootID: int) -> ProcessNode:
        self.rootID = rootID
        self.processAlgorithms.UpdateRawRecipeDataCashe(self.rootID)
        rootNode: ProcessNode = self.processAlgorithms.CreateNode(self.rootID)
        self.processAlgorithms.GrowProcessNode(rootNode)
        return rootNode

    def PositionTree(self, rootNode: ProcessNode) -> None:
        self.maxX = self.posAlgorithms.AssignX(rootNode)
        self.posAlgorithms.FlipHorizontally(rootNode,self.maxX)
        self.maxY = self.posAlgorithms.AssignY(rootNode, 0)
        shiftY: int = round((360 - (self.maxY - 20))/ 2)
        if shiftY<0:
            shiftY = 0
        self.maxY += shiftY
        self.posAlgorithms.Shift(rootNode, shiftY)

    def DrawConnections(self, node: ProcessNode) -> None:
        for child in node.children:
            x1: int = child.x + 180      # right edge of child
            y1: int = child.y + 45
            x2: int = node.x             # left edge of parent
            y2: int = node.y + 45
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

    def OnRecipeChanged(self, sender, app_data) -> int:
        forcedRecipeID: int = self.processAlgorithms.FindRecipeByName(app_data)
        itemID = dpg.get_item_user_data(sender)

        if type(itemID) is int:
            self.processAlgorithms.FindDefaultRecipe(itemID, forcedRecipeID)
            rootNode: ProcessNode = self.processAlgorithms.CreateNode(self.rootID)
            self.processAlgorithms.GrowProcessNode(rootNode)
        else:
            print("SPACE TIME CONTINUUM HAS BEEN BREACHED")

        return self.rootID

    def SetRates(self, root: ProcessNode | None = None):
        if root is None:
            root = self.rootNode
        else:
            self.rootNode = root
        finalQuantity: float = dpg.get_value("rateSlider")
        recipeID: int | None = self.processAlgorithms.GetRawRecipe(root.itemID)
        if recipeID is not None:
            recipeParams: tuple[str, str, float] = self.ratesAlgorithms.GetRecipeParams(recipeID)
            belts: int = self.ratesAlgorithms.CalculateBelts(finalQuantity)
            assemblersQuantity: float = finalQuantity * self.ratesAlgorithms.CheckProductsPerRecipe(recipeID, root.itemID)
            assemblers: int = self.ratesAlgorithms.CalculateAssemblers(assemblersQuantity, recipeParams)
            msg: str = self.ratesAlgorithms.MakeRecipeText(recipeParams, finalQuantity, assemblers, belts)
            dpg.set_value(root.QuantityDisplay, msg)
            finalQuantity = assemblersQuantity
            for child in root.children:
                quantity = self.ratesAlgorithms.CalculateQuantity(child, finalQuantity, recipeID)
                self.SetRate(child,quantity)
        
    def SetRate(self, node: ProcessNode, desiredQuantity: float):
        recipeID: int | None = self.processAlgorithms.GetRawRecipe(node.itemID)
        if recipeID is not None:
            recipeParams: tuple[str, str, float] = self.ratesAlgorithms.GetRecipeParams(recipeID)
            assemblersQuantity: float = desiredQuantity * self.ratesAlgorithms.CheckProductsPerRecipe(recipeID, node.itemID)
            assemblers: int = self.ratesAlgorithms.CalculateAssemblers(assemblersQuantity, recipeParams)
            belts: int = self.ratesAlgorithms.CalculateBelts(desiredQuantity)
            msg: str = self.ratesAlgorithms.MakeRecipeText(recipeParams, desiredQuantity, assemblers, belts)
            dpg.set_value(node.QuantityDisplay, msg)
            desiredQuantity *= self.ratesAlgorithms.CheckProductsPerRecipe(recipeID, node.itemID)
            for child in node.children:
                quantity = self.ratesAlgorithms.CalculateQuantity(child, desiredQuantity, recipeID)
                self.SetRate(child,quantity)
        else:
            dpg.set_value(node.QuantityDisplay, f"{desiredQuantity:.2f}/min")