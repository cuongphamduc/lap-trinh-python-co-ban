import csv
import json
from abc import ABC, abstractmethod
from pathlib import Path


class KhoLuuTru(ABC):
    """Giao diện chung: nơi lưu danh sách bản ghi (mỗi bản ghi là dict)."""

    @abstractmethod
    def luu(self, ban_ghi: list[dict]) -> None:
        """Ghi toàn bộ danh sách bản ghi."""

    @abstractmethod
    def nap(self) -> list[dict]:
        """Đọc và trả về danh sách bản ghi."""


class KhoJSON(KhoLuuTru):
    def __init__(self, tep: str) -> None:
        self.tep = Path(tep)

    def luu(self, ban_ghi: list[dict]) -> None:
        noi_dung = json.dumps(ban_ghi, ensure_ascii=False, indent=2)
        self.tep.write_text(noi_dung, encoding="utf-8")

    def nap(self) -> list[dict]:
        return json.loads(self.tep.read_text(encoding="utf-8"))


class KhoCSV(KhoLuuTru):
    def __init__(self, tep: str) -> None:
        self.tep = Path(tep)

    def luu(self, ban_ghi: list[dict]) -> None:
        with open(self.tep, "w", encoding="utf-8", newline="") as f:
            ghi = csv.DictWriter(f, fieldnames=list(ban_ghi[0]))
            ghi.writeheader()
            ghi.writerows(ban_ghi)

    def nap(self) -> list[dict]:
        with open(self.tep, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))


def sao_chep(nguon: KhoLuuTru, dich: KhoLuuTru) -> int:
    """Chép dữ liệu từ kho này sang kho khác; trả về số bản ghi."""
    ban_ghi = nguon.nap()
    dich.luu(ban_ghi)
    return len(ban_ghi)
