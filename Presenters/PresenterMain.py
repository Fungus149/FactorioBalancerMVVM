import dearpygui.dearpygui as dpg

from Presenters.PresenterProcess import Presenter as ProcViewmodel
from Algorithms.AlgorithmsMain import Algorithms
from Database.Repository import Repository

class Presenter:
    def __init__(self, repo: Repository, procViewmodel: ProcViewmodel) -> None:
        self.mainAlgorithms: Algorithms = Algorithms(repo)
        self.procViewmodel: ProcViewmodel = procViewmodel

    def LoadModData(self, modName: str, isForcedRefresh: bool = False) -> None:
        self.mainAlgorithms.LoadModData(modName, isForcedRefresh)

    def GetItemsNames(self) -> list[str]:
        names: list[str] = self.mainAlgorithms.productsNames
        return [name.replace('-',' ') for name in names]
        
    def Resize(self) -> None:
        if dpg.does_item_exist("searchSuggestions"):
            pos: list[int] = dpg.get_item_pos("searchBar")
            dpg.configure_item("searchSuggestions",pos=(pos[0], pos[1]+19))

    # def OnSearchbarClick(self) -> None:
    #     self.Resize()
    #     self.CreateSuggestionsListbox()
    #     dpg.show_item("searchSuggestions")

    def SelectItem(self, app_data: str) -> int:
        dpg.hide_item("searchSuggestions")
        return self.mainAlgorithms.GetItemByName(app_data)

    def OnSearchSuggestionsRefresh(self, _, app_data: str) -> None:
        filteredProducts: list[str] = self.mainAlgorithms.GetFilteredNames(app_data)
        filteredProducts = [product for product in filteredProducts]
        dpg.configure_item("searchSuggestions",items = filteredProducts)

    def SliderSnapToTen(self, sender, app_data) -> None:
        snapped: int = round(app_data / 60) * 60
        dpg.set_value(sender, snapped)
        self.procViewmodel.SetRates()

    def OnButtonShift(self, increase:bool) -> None:
        value: int = dpg.get_value("rateSlider")
        if(increase and value > 0):
            shifted: float = value + 60 if(increase) else value - 60
            dpg.set_value("rateSlider",shifted)
            self.procViewmodel.SetRates()

    # _onResultChanged: list[Callable[[],None]]

    # def BindResultChanged(self, callback: Callable[[],None]) -> None:
    #         self._onResultChanged.append(callback)

    # def NotifyResultChanged(self) -> None:
    #     for call in self._onResultChanged:
    #         call()