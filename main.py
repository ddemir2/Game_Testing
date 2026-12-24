'''
Version 1.12
Winter Wombat III
Allows Multiple Input Streams
'''

import game_utils as gu
import game_ui as gui

if __name__ == "__main__":
    adder_1         = gu.Simple_Adder(operand = 1,            title_private="ADDER_1",      config="DD",  title_public='Adder',             loud_debug=False)
    adder_2         = gu.Simple_Adder(operand = 3,            title_private="ADDER_2",      config="DD",  title_public='Adder',             loud_debug=False)
    adder_3         = gu.Simple_Adder(operand = 6,            title_private="ADDER_3",      config="DD",  title_public= 'Adder',            loud_debug=False)
    input_stream    = gu.Input_Stream(input_data=[4,5],     title_private="INPUT_STREAM",   config="N/A", title_public='Input_1',            loud_debug=False)
    input_stream_2  = gu.Input_Stream(input_data=[6,7],     title_private="INPUT_STREAM_2", config="N/A", title_public='Input_2',           loud_debug=False)
    eval_config  = {'truth_statement': [14, 16], 'logic_text': 'contains 14 and 16'}
    eval_1       = gu.Evaluator(                           title_private="EVAL_1",       config=eval_config, title_public='Output',  loud_debug=False)
    mymap        = gu.Map(gu.CLASSIC_TESTING_GAME_BOARD_SIZE, gu.CLASSIC_TESTING_GAME_BOARD_SIZE, loud_debug=True)

    mymap.install_machine(input_stream,     [2,0], output_directions=[gu.RIGHT])
    mymap.install_machine(input_stream_2,   [3,0], output_directions=[gu.UP_RIGHT])
    mymap.install_machine(adder_1,          [2,1], output_directions=[gu.RIGHT])
    mymap.install_machine(adder_2,          [2,2], output_directions=[gu.UP])
    mymap.install_machine(adder_3,          [1,2], output_directions=[gu.RIGHT])
    mymap.install_machine(eval_1,           [1,3], output_directions=[gu.END])

    root = gui.ctk.CTk()
    root.title("Game Board GUI")
    root.geometry("1000x700")
    root.minsize(800, 600)
    app = gui.GUI(root, mymap)
    app.run_route()
    root.mainloop()
