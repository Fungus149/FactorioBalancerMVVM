import dearpygui.dearpygui as dpg

from View.ViewProcess import View as ProcessView
from View.ViewSuggestions import View as SuggestionsView
from Viewmodels.ViewmodelMain import Viewmodel as MainViewmodel
from Viewmodels.ViewmodelProcess import Viewmodel as ProcViewmodel
from Database.Repository import Repository

class View:
    def __init__(self) -> None:
        repo: Repository = Repository()
        procViewmodel: ProcViewmodel = ProcViewmodel(repo)

        self.processView: ProcessView = ProcessView(procViewmodel)
        self.viewmodel: MainViewmodel = MainViewmodel(repo, procViewmodel)
        self.suggestionsView: SuggestionsView = SuggestionsView(self.viewmodel, procViewmodel)

    def OnSearchSuggestionSelected(self, _, app_data: str):
        rootID: int = self.viewmodel.SelectItem(app_data)
        self.processView.Build(rootID)

    def Execute(self) -> None:
        self.viewmodel.LoadModData("Pyanodons")

        dpg.create_context()
        dpg.create_viewport(title = "Factorio Balancer")

        with dpg.window(tag = "root",label = "Root", no_scrollbar = True):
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
                        auto_select_all=True,width=400,
                        track_offset = 0.0
                    )
                    with dpg.item_handler_registry(tag="searchbarHandler"):
                        dpg.add_item_clicked_handler(callback=self.suggestionsView.OnSearchBarClick)
                    dpg.bind_item_handler_registry("searchBar", "searchbarHandler")
                # with dpg.table_row
            # with dpg.table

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
                # with dpg.table_row():
            # with dpg.table(header_row=False):
        # with dpg.window(tag = "root",label = "Root", no_scrollbar = True):

        dpg.setup_dearpygui()

        dpg.show_viewport()
        dpg.maximize_viewport()
        dpg.set_viewport_min_width(400)
        dpg.set_viewport_min_height(400)
        dpg.set_primary_window("root", True)
        dpg.set_viewport_resize_callback(self.viewmodel.Resize)

        dpg.start_dearpygui()

        dpg.destroy_context()