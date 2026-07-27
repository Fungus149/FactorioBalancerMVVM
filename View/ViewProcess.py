import dearpygui.dearpygui as dpg

from Models.Objects import ProcessNode

from Viewmodels.ViewmodelProcess import Viewmodel

class View:
    def __init__(self, procViewmodel: Viewmodel) -> None:
        self.viewmodel: Viewmodel = procViewmodel

    def Build(self, rootID: int) -> None:
        if dpg.does_item_exist("processWindow"):
            dpg.delete_item("processWindow")

        tree: ProcessNode = self.viewmodel.BuildTree(rootID)
        self.viewmodel.PositionTree(tree)

        with dpg.child_window(
            parent="root",
            tag="processWindow",
            autosize_x=True,
            horizontal_scrollbar=True,
            height=dpg.get_viewport_height() - 114
        ):
            width, height = self.viewmodel.FindGraphSize()
            dpg.add_drawlist(
                tag="processLines",
                width=width,
                height=height
            )
            self.viewmodel.DrawConnections(tree)
            self.DrawFromNode(tree)
            self.viewmodel.SetRates(tree)
        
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
                    height=110,
                    pos=(node.x, node.y),
                    border=True
                ):
                    with dpg.group():
                        dpg.add_text(node.itemName)
                        node.QuantityDisplay = int(dpg.add_text("Temp quantity\nTemp machines\nTemp belts"))
                        if not node.isRaw:  
                            dpg.add_combo(
                                items=["raw",*node.recipesNames],
                                default_value=node.defaultRecipeName,
                                callback=self.OnRecipeChanged,
                                user_data=node.itemID,
                                width=180
                            )
                # with dpg.child_window(
            # with dpg.group():
        # with dpg.group(horizontal=True):
        dpg.configure_item("searchSuggestions")

    def OnRecipeChanged(self, sender, app_data):
        rootID: int = self.viewmodel.OnRecipeChanged(sender, app_data)
        self.Build(rootID)
    
