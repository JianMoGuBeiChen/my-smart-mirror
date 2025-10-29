import os
def is_headless(): return os.environ.get("DISPLAY") is None
if __name__=="__main__":
    if is_headless():
        from ui.cli_view import display_cli; display_cli()
    else:
        from ui.gui_view import run_gui; run_gui()
