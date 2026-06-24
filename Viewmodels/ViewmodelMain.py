import dearpygui.dearpygui as dpg
from typing import Callable

from Algorithms.AlgorithmsMain import Algorithms
mainAlgorithms:Algorithms = Algorithms()


class Viewmodel:

    # _onResultChanged: list[Callable[[],None]]

    # def BindResultChanged(self, callback: Callable[[],None]) -> None:
    #         self._onResultChanged.append(callback)

    # def NotifyResultChanged(self) -> None:
    #     for call in self._onResultChanged:
    #         call()
    def ReadModData(self,modName) -> None:
        mainAlgorithms.ReadModData(modName)

    def GetItemsNames(self) -> list[str]:
        return mainAlgorithms.GetProductsNames()
        
    def Resize(self) -> None:
        pos: list[int] = dpg.get_item_pos("searchBar")
        dpg.configure_item("searchSuggestions",pos=(pos[0], pos[1]+19))

    def OnSearchbarClick(self) -> None:
        self.Resize()
        dpg.show_item("searchSuggestions")

    def OnSearchSuggestionsSelect(self, _, app_data: str):
        mainAlgorithms.FindItemByName(app_data)
        dpg.set_item_user_data("menuBar",processData)
        ProcessFrame.Refresh()
        dpg.hide_item("searchSuggestions")

    def OnSearchSuggestionsRefresh(self, _, app_data: str) -> None:
        if app_data != None:
            dpg.configure_item("searchSuggestions",items=filteredProducts)
        filteredProducts: list[str] = list(filter(lambda product: dpg.get_value("searchBar") in product,productsList))
    #     dpg.configure_item("searchSuggestions",items=filteredProducts)

    def SliderSnapToTen(self, sender, app_data):
        snapped:int = round(app_data / 60) * 60
        dpg.set_value(sender, snapped)

    def OnButtonShift(self, increase:bool):
        if(not increase and dpg.get_value("rateSlider") <= 0):
            return
        shifted:int = dpg.get_value("rateSlider") + 60 if(increase) else dpg.get_value("rateSlider") - 60
        dpg.set_value("rateSlider",shifted)

    # def FindIngredients(processData: pd.DataFrame):
    #     ingredients: list[str]
    #     ingredientsMessage: str

    #     ingredientsMessage = "Required ingredients:\n"
    #     ingredients = processData["ingredients"].values[0].split(';')
    #     for ingredient in ingredients:
    #         ingredientsMessage += ingredient + ",\n"
    #     dpg.configure_item("out1", default_value=ingredientsMessage)