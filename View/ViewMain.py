import dearpygui.dearpygui as dpg

from Viewmodels.ViewmodelMain import Viewmodel
from View.ViewProcess import View as ProcessView
from Database.Repository import Repository

class View:
    def __init__(self) -> None:
        self.repo: Repository = Repository()
        self.viewmodel: Viewmodel = Viewmodel(self.repo)
        self.processView: ProcessView = ProcessView(self.repo)

    def OnSearchSuggestionSelected(self, _, app_data: str):
        rootID: int = self.viewmodel.SelectItem(app_data)
        self.processView.Build(rootID)

    def Execute(self) -> None:
        self.viewmodel.LoadModData("Pyanodons")

        dpg.create_context()
        dpg.create_viewport(title = "Factorio Balancer")

        with dpg.window(tag = "root",label = "Root"):
            with dpg.table(header_row=False):
                dpg.add_table_column(width_fixed=True)
                dpg.add_table_column(width_stretch=True)
                dpg.add_table_column(width_fixed=True)
                
                with dpg.table_row():
                    with dpg.menu(label="File"):
                        dpg.add_menu_item(label="Save")
                        dpg.add_menu_item(label="Load")
                        with dpg.menu(label="Settings"):
                            dpg.add_menu_item(label="mod")
                            dpg.add_menu_item(label="assemblers rates")
                            dpg.add_menu_item(label="belt rates")
                            dpg.add_menu_item(label="Color preferences")

                    dpg.add_spacer()
                    dpg.add_input_text(
                        tag="searchBar",
                        hint="Search for product...", 
                        callback=self.viewmodel.OnSearchSuggestionsRefresh, 
                        auto_select_all=True,width=400
                    )
                    with dpg.item_handler_registry(tag="searchbarHandler"):
                        dpg.add_item_clicked_handler(callback=self.viewmodel.OnSearchbarClick)
                    dpg.bind_item_handler_registry("searchBar", "searchbarHandler")
                # with dpg.table_row
            # with dpg.table

            pos: list[int] = dpg.get_item_pos("searchbarHandler")

            dpg.add_listbox(
                items=self.viewmodel.GetItemsNames(),
                tag="searchSuggestions",
                callback=self.OnSearchSuggestionSelected, 
                width=dpg.get_item_configuration("searchBar")["width"],
                num_items=10,
                pos=(pos[0], pos[1] + 30),
                show=False
            )

            with dpg.table(header_row=False):
                dpg.add_table_column(width_fixed=True,init_width_or_weight=20)
                dpg.add_table_column(width_stretch=True)
                dpg.add_table_column(width_fixed=True,init_width_or_weight=20)
                with dpg.table_row():
                    dpg.add_button(
                        label="<",
                        callback = lambda*_:self.viewmodel.OnButtonShift(False)
                    )
                    dpg.add_slider_int(
                        label="rate",
                        tag="rateSlider",
                        max_value=3600,
                        callback=self.viewmodel.SliderSnapToTen, 
                        width=-1
                    )
                    dpg.add_button(
                        label=">",
                        callback = lambda*_:self.viewmodel.OnButtonShift(True)
                    )

            dpg.add_spacer(tag = "placeholder",height=360)
            # with dpg.table(tag ="displayFrame",header_row=False):
            #     dpg.add_table_column(width_stretch=True)
            #     dpg.add_table_column(width_stretch=True)
            #     with dpg.table_row(height=240):
            #         dpg.add_text(default_value="Required ingredients:\n",tag = "out1")
            #         dpg.add_text(default_value="Required assemblers:\n",tag = "out2")

        dpg.setup_dearpygui()

        dpg.show_viewport()
        dpg.maximize_viewport()
        dpg.set_viewport_min_width(400)
        dpg.set_viewport_min_height(400)
        dpg.set_primary_window("root", True)
        dpg.set_viewport_resize_callback(self.viewmodel.Resize)

        dpg.start_dearpygui()

        dpg.destroy_context()