

class Prompt:

    def __init__(self, prompt="", df=None, x=None, y=None, z=None, previous_code="", previous_error="", data={}):

        raise NotImplementedError

    def input_data_str(self):
        pass


    @property
    def value(self):
        pass
