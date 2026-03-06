class BaseStrategy:
    def generate_signal(self, data) -> str:
        raise NotImplementedError
