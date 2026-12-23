from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


class VmlSignatureLinesWriter:
    def __init__(self, builder: NrxXmlBuilder) -> None:
        self.__builder: NrxXmlBuilder = builder
        self.__addl_xml: str = None
        self.__allow_comments: bool = False
        self.__id: str = None
        self.__prov_id: str = None
        self.__show_date: bool = False
        self.__instructions: str = None
        self.__prov_url: str = None
        self.__suggested_signer: str = None
        self.__suggested_signer_2: str = None
        self.__suggested_signere_mail: str = None
        self.__is_signature_line: bool = False
        self.__instructions_set: bool = False
        self.__attr_count: int = 0

    def add_attribute(self, key: int, value: object) -> None:
        self.__attr_count += 1
        if key == shapeattr.SigSetupAddlXml:
            self.__addl_xml = value
        elif key == shapeattr.SigSetupAllowComments:
            self.__allow_comments = value
        elif key == shapeattr.SigSetupId:
            self.__id = value
        elif key == shapeattr.IsSignatureLine:
            self.__is_signature_line = value
        elif key == shapeattr.SigSetupProvId:
            self.__prov_id = value
        elif key == shapeattr.SigSetupShowSignDate:
            self.__show_date = value
        elif key == shapeattr.SigSetupSignInst:
            self.__instructions = value
        elif key == shapeattr.SigSetupProvUrl:
            self.__prov_url = value
        elif key == shapeattr.SigSetupSuggSigner:
            self.__suggested_signer = value
        elif key == shapeattr.SigSetupSuggSigner2:
            self.__suggested_signer_2 = value
        elif key == shapeattr.SigSetupSuggSignerEmail:
            self.__suggested_signere_mail = value
        elif key == shapeattr.SigSetupSignInstSet:
            self.__instructions_set = value

    def write(self) -> None:
        if self.__attr_count == 0:
            return
        self.__builder.start_element("o:signatureline")
        self.__builder.write_attribute("o:addlxml", self.__addl_xml)
        self.__builder.write_attribute("allowcomments", self.__allow_comments)
        self.__builder.write_attribute("id", self.__id)
        self.__builder.write_attribute("issignatureline", self.__is_signature_line)
        self.__builder.write_attribute("provid", self.__prov_id)
        self.__builder.write_attribute("showsigndate", self.__show_date)
        self.__builder.write_attribute("o:signinginstructions", self.__instructions)
        self.__builder.write_attribute("signinginstructionsset", self.__instructions_set)
        self.__builder.write_attribute("o:sigprovurl", self.__prov_url)
        self.__builder.write_attribute("o:suggestedsigner", self.__suggested_signer)
        self.__builder.write_attribute("o:suggestedsigner2", self.__suggested_signer_2)
        self.__builder.write_attribute("o:suggestedsigneremail", self.__suggested_signere_mail)
        self.__builder.end_element()