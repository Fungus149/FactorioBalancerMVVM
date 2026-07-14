import dearpygui.dearpygui as dpg

from Models.Objects import ProcessNode

from Viewmodels.ViewmodelProcess import Viewmodel
from Database.Repository import Repository

class View:
    def __init__(self, repo: Repository) -> None:
        self.viewmodel: Viewmodel = Viewmodel(repo)

    def Build(self, rootID: int) -> None:
        if dpg.does_item_exist("processTable"):
            dpg.delete_item("processTable")
        else:
            dpg.delete_item("placeholder")

        with dpg.child_window(
            parent="root",
            tag="processTable",
            autosize_x=True,
            autosize_y=True
        ):
            tree: ProcessNode = self.viewmodel.BuildTree(rootID)
            self.DrawFromNode(tree)

    def DrawFromNode(self, node):
        with dpg.group(horizontal=True):
            if node.children:
                with dpg.group():
                    for child in node.children:
                        self.DrawFromNode(child)
            with dpg.group():
                dpg.add_spacer(height=20)
                if node.isRaw:
                    dpg.add_text(node.itemName)
                else:
                    dpg.add_combo(
                        items=node.availableRecipes,
                        default_value=node.recipeName,
                        callback=self.viewmodel.OnRecipeChanged,
                        user_data=node.itemID,
                        width=180
                    )