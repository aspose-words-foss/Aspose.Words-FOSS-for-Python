from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.guides.idmlformulafactory import IDmlFormulaFactory
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.absolutevaluecallback import AbsoluteValueCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.adddividecallback import AddDivideCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.addsubtractcallback import AddSubtractCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.arctancallback import ArcTanCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.cosinearctancallback import CosineArcTanCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.cosinecallback import CosineCallback
    from aspose.words_foss.model.drawing.core.dml.guides.dmlformula import DmlFormula
    from aspose.words_foss.model.drawing.core.dml.guides.dmloneargumentformula import DmlOneArgumentFormula
    from aspose.words_foss.model.drawing.core.dml.guides.dmlthreeargumentformula import DmlThreeArgumentFormula
    from aspose.words_foss.model.drawing.core.dml.guides.dmltwoargumentformula import DmlTwoArgumentFormula
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.ifelsecallback import IfElseCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.literalvaluecallback import LiteralValueCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.maximumvaluecallback import MaximumValueCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.minimumvaluecallback import MinimumValueCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.modulocallback import ModuloCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.multiplydividecallback import MultiplyDivideCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.pintocallback import PinToCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.sinearctancallback import SineArcTanCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.sinecallback import SineCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.squarerootcallback import SquareRootCallback
    from aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.tangentcallback import TangentCallback
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    AbsoluteValueCallback = _lazy_import(globals(), 'AbsoluteValueCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.absolutevaluecallback', 'AbsoluteValueCallback')
    AddDivideCallback = _lazy_import(globals(), 'AddDivideCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.adddividecallback', 'AddDivideCallback')
    AddSubtractCallback = _lazy_import(globals(), 'AddSubtractCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.addsubtractcallback', 'AddSubtractCallback')
    ArcTanCallback = _lazy_import(globals(), 'ArcTanCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.arctancallback', 'ArcTanCallback')
    CosineArcTanCallback = _lazy_import(globals(), 'CosineArcTanCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.cosinearctancallback', 'CosineArcTanCallback')
    CosineCallback = _lazy_import(globals(), 'CosineCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.cosinecallback', 'CosineCallback')
    DmlOneArgumentFormula = _lazy_import(globals(), 'DmlOneArgumentFormula', 'aspose.words_foss.model.drawing.core.dml.guides.dmloneargumentformula', 'DmlOneArgumentFormula')
    DmlThreeArgumentFormula = _lazy_import(globals(), 'DmlThreeArgumentFormula', 'aspose.words_foss.model.drawing.core.dml.guides.dmlthreeargumentformula', 'DmlThreeArgumentFormula')
    DmlTwoArgumentFormula = _lazy_import(globals(), 'DmlTwoArgumentFormula', 'aspose.words_foss.model.drawing.core.dml.guides.dmltwoargumentformula', 'DmlTwoArgumentFormula')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IfElseCallback = _lazy_import(globals(), 'IfElseCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.ifelsecallback', 'IfElseCallback')
    LiteralValueCallback = _lazy_import(globals(), 'LiteralValueCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.literalvaluecallback', 'LiteralValueCallback')
    MaximumValueCallback = _lazy_import(globals(), 'MaximumValueCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.maximumvaluecallback', 'MaximumValueCallback')
    MinimumValueCallback = _lazy_import(globals(), 'MinimumValueCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.minimumvaluecallback', 'MinimumValueCallback')
    ModuloCallback = _lazy_import(globals(), 'ModuloCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.modulocallback', 'ModuloCallback')
    MultiplyDivideCallback = _lazy_import(globals(), 'MultiplyDivideCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.multiplydividecallback', 'MultiplyDivideCallback')
    PinToCallback = _lazy_import(globals(), 'PinToCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.pintocallback', 'PinToCallback')
    SineArcTanCallback = _lazy_import(globals(), 'SineArcTanCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.sinearctancallback', 'SineArcTanCallback')
    SineCallback = _lazy_import(globals(), 'SineCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.sinecallback', 'SineCallback')
    SquareRootCallback = _lazy_import(globals(), 'SquareRootCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.squarerootcallback', 'SquareRootCallback')
    TangentCallback = _lazy_import(globals(), 'TangentCallback', 'aspose.words_foss.model.drawing.core.dml.guides.formulacallbacks.tangentcallback', 'TangentCallback')


class DmlFormulaFactory(IDmlFormulaFactory):
    def create(self, formula: str) -> DmlFormula:
        formula_parts = DmlFormulaFactory.parse_formula(formula)

        formula_type = formula_parts[0]

        if formula_type == "*/":
            dml_formula = DmlThreeArgumentFormula(formula_parts, MultiplyDivideCallback())
        elif formula_type == "+-":
            dml_formula = DmlThreeArgumentFormula(formula_parts, AddSubtractCallback())
        elif formula_type == "+/":
            dml_formula = DmlThreeArgumentFormula(formula_parts, AddDivideCallback())
        elif formula_type == "?:":
            dml_formula = DmlThreeArgumentFormula(formula_parts, IfElseCallback())
        elif formula_type == "abs":
            dml_formula = DmlOneArgumentFormula(formula_parts, AbsoluteValueCallback())
        elif formula_type == "at2":
            dml_formula = DmlTwoArgumentFormula(formula_parts, ArcTanCallback())
        elif formula_type == "cat2":
            dml_formula = DmlThreeArgumentFormula(formula_parts, CosineArcTanCallback())
        elif formula_type == "cos":
            dml_formula = DmlTwoArgumentFormula(formula_parts, CosineCallback())
        elif formula_type == "max":
            dml_formula = DmlTwoArgumentFormula(formula_parts, MaximumValueCallback())
        elif formula_type == "min":
            dml_formula = DmlTwoArgumentFormula(formula_parts, MinimumValueCallback())
        elif formula_type == "mod":
            dml_formula = DmlThreeArgumentFormula(formula_parts, ModuloCallback())
        elif formula_type == "pin":
            dml_formula = DmlThreeArgumentFormula(formula_parts, PinToCallback())
        elif formula_type == "sat2":
            dml_formula = DmlThreeArgumentFormula(formula_parts, SineArcTanCallback())
        elif formula_type == "sin":
            dml_formula = DmlTwoArgumentFormula(formula_parts, SineCallback())
        elif formula_type == "sqrt":
            dml_formula = DmlOneArgumentFormula(formula_parts, SquareRootCallback())
        elif formula_type == "tan":
            dml_formula = DmlTwoArgumentFormula(formula_parts, TangentCallback())
        elif formula_type == "val":
            dml_formula = DmlOneArgumentFormula(formula_parts, LiteralValueCallback())
        else:
            raise ArgumentOutOfRangeException(
                "formula", f"Unknown formula type '{formula_type}'."
            )

        dml_formula.source = formula

        return dml_formula

    @staticmethod
    def parse_formula(formula: str) -> list[str]:
        formula_parts = formula.split(" ")
        formula_parts = DmlFormulaFactory.remove_empty_entities(formula_parts)
        if len(formula_parts) == 0:
            raise ArgumentOutOfRangeException(
                "formula", f"Bad formula '{formula}'."
            )
        return formula_parts

    @staticmethod
    def remove_empty_entities(parts: list[str]) -> list[str]:
        result = [s for s in parts if stringutil.has_chars(s)]
        return result