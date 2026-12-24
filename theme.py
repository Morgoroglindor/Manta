"""theme.py - what the shared splash.py asks of a program: where its files are and whether it is dark (Manta is always light)."""
import os
import sys


def resource(name):
    p = os.path.join(getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__))), name)
    return p if os.path.exists(p) else ''


def load_pref():
    return 'light'


def resolve(pref, app=None):
    return pref
