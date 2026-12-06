class PlategaError(Exception):
    pass


class PlategaAPIError(PlategaError):
    def __init__(
        self,
        status_code: int,
        message: str
    ):
        super().__init__(f"Platega API error {status_code}: {message}")