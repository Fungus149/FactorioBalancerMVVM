import dearpygui.dearpygui as dpg

from Viewmodels.ViewmodelMain import Viewmodel
from Viewmodels.ViewmodelProcess import Viewmodel as ProcViewmodel
from View.ViewProcess import View as ProcessView

class View:
    def __init__(self, viewmodel: Viewmodel, procViewmodel: ProcViewmodel) -> None:
        self.viewmodel: Viewmodel = viewmodel
        self.processView: ProcessView = ProcessView(procViewmodel)

    def OnSearchSuggestionSelected(self, _, app_data: str) -> None:
        rootID: int = self.viewmodel.SelectItem(app_data)
        self.processView.Build(rootID)

    def CreateSuggestionsListbox(self) -> None:
        if dpg.does_item_exist("searchSuggestions"):
            dpg.delete_item("searchSuggestions")
        pos: list[int] = dpg.get_item_pos("searchbarHandler")
        dpg.add_listbox(
            parent="root",
            items=self.viewmodel.GetItemsNames(),
            tag="searchSuggestions",
            callback=self.OnSearchSuggestionSelected, 
            width=dpg.get_item_configuration("searchBar")["width"],
            num_items=10,
            pos=(pos[0], pos[1] + 30)
        )
        
    def OnSearchBarClick(self, _, app_data: str) -> None:
        self.CreateSuggestionsListbox()
        self.viewmodel.Resize()