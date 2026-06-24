import dearpygui.dearpygui as dpg

dpg.delete_item("placeholder")
dpg.delete_item("processTable")
with dpg.table(parent="root", tag ="processTable",header_row=False,before="displayFrame"):
    dpg.add_table_column(width_stretch=True)
    # dpg.add_table_column(width_stretch=True)
    with dpg.table_row(height=360):
        with dpg.group():
    #         dpg.add_spacer(height=111)
    #         dpg.add_menu(label = "Procedure")
    #         dpg.add_spacer(height=111)
    #         dpg.add_menu(label = "Procedure")
    #     with dpg.group():
            dpg.add_spacer(height=171)
            dpg.add_combo(
                items = ["raw"] + processData["recipe"].astype(str).tolist(),
                default_value=processData["products"].values[0],
                callback=OnProcessSelect
                user_data=0
            )
    # with dpg.table_row
# with dpg.table
dpg.set_item_user_data("processTable",processData) 