from typing import List, Dict, Any, Optional

class SymbolTable:
    def __init__(self):
        # TAB: Identifier Table
        # Struktur: {id, obj, type, ref, nrm, lev, adr, link}
        self.tab: List[Dict[str, Any]] = []

        # BTAB: Block Table (Procedures/Functions/Records)
        # Struktur: {last, lpar, psze, vsze}
        self.btab: List[Dict[str, Any]] = []

        # ATAB: Array Table
        # Struktur: {xtyp, etyp, eref, low, high, elsz, size}
        self.atab: List[Dict[str, Any]] = []

        self.display: List[int] = [] 
        self.level = 0

        self._init_tables()

    def _init_tables(self):
        for _ in range(29):
            self.tab.append({"id": "", "obj": 0, "type": 0, "ref": 0, "nrm": 0, "lev": 0, "adr": 0, "link": 0})
        
        self.btab.append({
            "last": 0, "lpar": 0, "psze": 0, "vsze": 0
        })
        self.display.append(0)

    def enter_block(self):
        self.level += 1
        self.btab.append({
            "last": 0, "lpar": 0, "psze": 0, "vsze": 0
        })
        self.display.append(len(self.btab) - 1)
        return len(self.btab) - 1

    def exit_block(self):
        self.display.pop()
        self.level -= 1

    def add_identifier(self, name: str, obj: int, type_idx: int, ref: int = 0) -> int:
        
        current_block_idx = self.display[self.level]
        last_in_block = self.btab[current_block_idx]["last"]
        
        new_entry = {
            "id": name,
            "obj": obj,
            "type": type_idx,
            "ref": ref,
            "nrm": 1,
            "lev": self.level,
            "adr": self.btab[current_block_idx]["vsze"], 
            "link": last_in_block
        }
        
        self.tab.append(new_entry)
        new_idx = len(self.tab) - 1
        
        self.btab[current_block_idx]["last"] = new_idx
        
        if obj == 1:
            self.btab[current_block_idx]["vsze"] += 1
            
        return new_idx

    def add_array_info(self, xtyp: int, etyp: int, low: int, high: int) -> int:
        self.atab.append({
            "xtyp": xtyp,
            "etyp": etyp,
            "eref": 0,
            "low": low,
            "high": high,
            "elsz": 1,
            "size": (high - low + 1)
        })
        return len(self.atab)
    
    def lookup(self, name: str) -> int:
        for lev in range(self.level, -1, -1):
            block_idx = self.display[lev]
            curr = self.btab[block_idx]["last"]
            while curr > 0:
                if self.tab[curr]["id"] == name:
                    return curr
                curr = self.tab[curr]["link"]
        return 0
    
    def lookup_in_block(self, name: str, block_idx: int) -> int:
        # Khusus untuk Record field access: Cari hanya di dalam block tertentu
        curr = self.btab[block_idx]["last"]
        while curr > 0:
            if self.tab[curr]["id"] == name:
                return curr
            curr = self.tab[curr]["link"]
        return 0

    def get_tab(self, idx: int):
        return self.tab[idx] if idx < len(self.tab) else None
    
    def get_atab(self, idx: int):
        real_idx = idx - 1
        return self.atab[real_idx] if 0 <= real_idx < len(self.atab) else None

    def get_btab(self, idx: int):
        return self.btab[idx] if idx < len(self.btab) else None