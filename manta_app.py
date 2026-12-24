"""manta_app.py - Manta for Windows: the loading window, then the program.   manta_app.py [structure file]

The log file and the crash handler are applog's, the same ones the other four programs use: a rotated log in
~/.config/manta, and an unexpected error written there with its traceback and shown with the details to hand.
"""
import sys

if __name__ == '__main__':                                  # the loading window, before the slow imports
    import splash
    splash.start(sys.argv)

if __name__ == '__main__':
    import applog
    applog.setup()                                          # also installs the crash handler (main() calls it again,
    from orcaapp.__main__ import main                        # which does nothing the second time)
    sys.exit(main(splash.show_window))
