import dearpygui.dearpygui as dpg

from Models.Objects import ProcessNode

from Viewmodels.ViewmodelProcess import Viewmodel
from Database.Repository import Repository

class View:
    def __init__(self, repo: Repository) -> None:
        self.viewmodel: Viewmodel = Viewmodel(repo)

    def Build(self, rootID: int) -> None:

        if dpg.does_item_exist("processWindow"):
            dpg.delete_item("processWindow")
        else:
            dpg.delete_item("placeholder")

        tree: ProcessNode = self.viewmodel.BuildTree(rootID)
        self.viewmodel.PositionTree(tree)

        with dpg.child_window(
            parent="root",
            tag="processWindow",
            autosize_x=True,
            autosize_y=True,
            horizontal_scrollbar=True,
            height=360
        ):
            width, height = self.viewmodel.FindGraphSize()
            print(f'{width = }')
            print(f'{height = }')
            dpg.add_drawlist(
                tag="processLines",
                width=width,
                height=height
            )
            self.viewmodel.DrawConnections(tree)
            self.DrawFromNode(tree)
        
    def DrawFromNode(self, node: ProcessNode, depth: int=0):
        with dpg.group(horizontal=True):
            if node.children:
                with dpg.group():
                    for child in node.children:
                        self.DrawFromNode(child)
            
            with dpg.group():
                dpg.add_spacer(height=20)
                dpg.add_spacer(width=depth * 20)
                with dpg.child_window(
                    width=220,
                    height=60,
                    pos=(node.x, node.y),
                    border=True
                ):
                    if node.isRaw:
                        dpg.add_text(node.itemName)
                    else:
                        with dpg.group():
                            dpg.add_text(node.itemName)
                            dpg.add_combo(
                                items=["raw",*node.recipesNames],
                                default_value=node.defaultRecipeName,
                                callback=self.viewmodel.OnRecipeChanged,
                                user_data=node.itemID,
                                width=180
                            )
                # with dpg.child_window(
            # with dpg.group():
        # with dpg.group(horizontal=True):
    
