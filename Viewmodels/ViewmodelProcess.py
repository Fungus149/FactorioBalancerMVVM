from Models.Objects import ProcessNode

from Algorithms.AlgorithmsProcess import Algorithms
from Database.Repository import Repository

class Viewmodel:
    def __init__(self, repo: Repository) -> None:
        self.algorithms:Algorithms = Algorithms(repo)

    def BuildTree(self, rootID: int) -> ProcessNode:
        rootNode: ProcessNode = self.algorithms.BuildTree(rootID)
        return rootNode

    def OnRecipeChanged(self):
        pass

    def Recalculate(self):
        pass

    # ChangeRate