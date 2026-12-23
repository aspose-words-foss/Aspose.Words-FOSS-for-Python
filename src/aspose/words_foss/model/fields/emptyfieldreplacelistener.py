from aspose.words_foss.model.fields.ifieldreplacelistener import IFieldReplaceListener


class EmptyFieldReplaceListener(IFieldReplaceListener):
    Instance: "EmptyFieldReplaceListener"

    def __init__(self) -> None:
        pass

    def before_replace_with_result(self) -> None:
        # Do nothing.
        pass


EmptyFieldReplaceListener.Instance = EmptyFieldReplaceListener()