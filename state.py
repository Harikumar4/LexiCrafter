from typing import TypedDict, Optional

class BookState(TypedDict):
    title: Optional[str]
    outline: Optional[str]
    chapter_text: Optional[str]
    proofread_text: Optional[str]
    user_confirmed: Optional[bool]