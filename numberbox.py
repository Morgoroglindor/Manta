"""
numberbox.py - the number field of every window: always a decimal point, as in the tables, the plots and the exported files, whatever
Windows is set to. A comma typed or pasted counts as the point (Qt alone would drop it, and 1,5 would become 15).
"""
from PyQt6 import QtCore, QtWidgets


class PointBox(QtWidgets.QDoubleSpinBox):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        c = QtCore.QLocale.c(); c.setNumberOptions(QtCore.QLocale.NumberOption.OmitGroupSeparator); self.setLocale(c)

    def validate(self, text, pos):
        state, _t, p = super().validate(text.replace(',', '.'), pos); return state, text.replace(',', '.'), p

    def valueFromText(self, text):
        return super().valueFromText(text.replace(',', '.'))
