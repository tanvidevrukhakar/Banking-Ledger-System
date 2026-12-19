class BankingError(Exception):
    pass


class InsufficientBalanceError(BankingError):
    pass


class InvalidAmountError(BankingError):
    pass


class AccountNotFoundError(BankingError):
    pass