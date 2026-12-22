'''
Version 1.10
Winter Wombat
Run Complex Route Done, Major Refactor Done
'''

import game_utils as gu
import game_ui as gui

if __name__ == "__main__":
    adder_1      = gu.Simple_Adder(operand = 1,            title_private="ADDER_1",      config="DD",  title_public='Adder',          loud_debug=False)
    adder_2      = gu.Simple_Adder(operand = 3,            title_private="ADDER_2",      config="DD",  title_public='Adder',          loud_debug=False)
    adder_3      = gu.Simple_Adder(operand = 6,            title_private="ADDER_3",      config="DD",  title_public= 'Adder',         loud_debug=False)
    input_stream = gu.Input_Stream(input_data=[1,2,6,4,2], title_private="INPUT_STREAM", config="N/A", title_public='Input',          loud_debug=False)
    eval_config  = {'truth_statement': [11, 12, 16], 'logic_text': 'contains 11, 12, and 16'}
    eval_1       = gu.Evaluator(                           title_private="EVAL_1",       config=eval_config, title_public='Output',  loud_debug=False)
    mymap        = gu.Map(gu.CLASSIC_TESTING_GAME_BOARD_SIZE, gu.CLASSIC_TESTING_GAME_BOARD_SIZE, loud_debug=True)

    mymap.install_machine(input_stream, [0,0], output_directions=[gu.DOWN])
    mymap.install_machine(adder_1,      [1,0], output_directions=[gu.UP_RIGHT])
    mymap.install_machine(adder_2,      [0,1], output_directions=[gu.DOWN_RIGHT])
    mymap.install_machine(adder_3,      [1,2], output_directions=[gu.RIGHT])
    mymap.install_machine(eval_1,       [1,3], output_directions=[gu.END])

    root = gui.ctk.CTk()
    root.title("Game Board GUI")
    root.geometry("1000x700")
    root.minsize(800, 600)
    app = gui.GUI(root, mymap)
    app.run_route()
    root.mainloop()
