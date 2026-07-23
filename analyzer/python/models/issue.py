from dataclasses import dataclass, asdict


@dataclass
class Issue:

    category: str
    rule: str
    severity: str
    line: int
    message: str
    suggestion: str

    def to_dict(self):
        return asdict(self)