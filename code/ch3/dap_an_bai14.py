def gom_dao_chu(cac_tu: list[str]) -> list[list[str]]:
    nhom = {}
    for tu in cac_tu:
        khoa = tuple(sorted(tu.lower()))
        nhom.setdefault(khoa, []).append(tu)
    return [ds for ds in nhom.values() if len(ds) > 1]


tu = ["listen", "silent", "python", "enlist", "night", "thing", "java"]
print(gom_dao_chu(tu))
