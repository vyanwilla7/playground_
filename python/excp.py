from typing import Optional

class StupidErr(Exception):
    def __init__(self, msg: str, value: Optional[int]) -> None:
        super().__init__(msg)
        
        self.message: str = msg
        self.val:  Optional[int] = value

    def __str__(self) -> str:
        return f"{self.message}(Value: {self.val})"


# make_excp: StupidErr = StupidErr("logical error", 1092)
# print(repr(make_excp))

try:
    raise StupidErr("logical error", 101);
except StupidErr as s_err:
    print(f"error: {s_err}")
