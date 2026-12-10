"""Measure compiled pooling text and literal sections and check 64 KiB code equivalence."""
import argparse
from hashlib import sha256
from pathlib import Path

from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("build_root", type=Path)
parser.add_argument("--before", type=Path)
args = parser.parse_args()
kernel = "esp_nn_max_pool_s8_esp32s3"


def fingerprint(path, entry):
    code, relocations = {}, {}

    def normalize(name):
        return name.removesuffix(entry) + "dispatch" if name.endswith("." + entry) else name

    with path.open("rb") as handle:
        elf = ELFFile(handle)
        for section in elf.iter_sections():
            if section.name.startswith((".text", ".literal")):
                code[normalize(section.name)] = section.data()
            if isinstance(section, RelocationSection):
                target = elf.get_section(section["sh_info"]).name
                if not target.startswith((".text", ".literal")):
                    continue
                symtab = elf.get_section(section["sh_link"])
                normalized = []
                for reloc in section.iter_relocations():
                    sym = symtab.get_symbol(reloc["r_info_sym"])
                    name = sym.name
                    if sym["st_shndx"] != "SHN_UNDEF" and sym["st_info"]["type"] == "STT_SECTION":
                        name = elf.get_section(sym["st_shndx"]).name
                    normalized.append((reloc["r_offset"], reloc["r_info_type"], reloc["r_addend"], normalize(name)))
                relocations[normalize(target)] = normalized
    return code, relocations


def size(code, kind):
    return sum(len(blob) for section, blob in code.items() if section.startswith(kind))


print("DCache_KiB,Line_bytes,Variant,Text_bytes,Literal_bytes")
for build in sorted(args.build_root.glob("bench-*-*")):
    if not (build / "bench_policy.elf").exists():
        continue
    cache, line = build.name.split("-")[1:]
    wrappers = build / "esp-idf/main/CMakeFiles/__idf_main.dir"
    production = build / "esp-idf/esp-nn/CMakeFiles/__idf_esp-nn.dir/src/pooling"
    generated = {}
    for mode in ("upstream", "approved", "current", "simple"):
        (obj,) = wrappers.rglob(mode + ".c.obj")
        generated[mode] = fingerprint(obj, f"bench_{mode}")
    trial = list(wrappers.rglob("trial.c.obj"))
    if trial:
        generated["trial"] = fingerprint(trial[0], "bench_trial")
    generated["candidate"] = fingerprint(production / (kernel + ".c.obj"), kernel)
    if args.before is not None and cache in ("32", "64"):
        before = args.before / f"{cache}-{line}.c.obj"
        assert fingerprint(before, kernel) == generated["candidate"], f"{cache}-{line} row guard changed code"
        print(f"# {cache}-{line} dispatcher matches the hardware-tested code before the 16 KiB row guard")
    generated["assembly"] = fingerprint(production / (kernel + ".S.obj"), kernel)
    for mode, (code, _) in generated.items():
        print(f"{cache},{line},{mode},{size(code, '.text')},{size(code, '.literal')}")
    if cache == "64":
        assert generated["approved"] == generated["candidate"], f"{cache}-{line} differs"
        for section, data in sorted(generated["candidate"][0].items()):
            print(f"# {cache}-{line} approved = candidate, {section}, {sha256(data).hexdigest()}")
