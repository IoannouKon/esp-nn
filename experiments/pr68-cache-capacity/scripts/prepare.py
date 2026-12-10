"""Generate benchmark copies of the production dispatchers with distinct entry points."""
import argparse
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
pool = Path("src/pooling/esp_nn_max_pool_s8_esp32s3.c")
master = "8ffbc88d61f62e741ad18c2e84f2634d7ef16a59"
approved = "d73a9c475fac0e4ae3a412c4772ad5edb59f94b7"
generalized = "6f6d43a6a65877cb7fc2a8dbc17fc7de8e657dcf"
current = "655478b0973074df995dc6781a28ce120a1a009a"


def read(revision, path=pool):
    return subprocess.check_output(["git", "-C", str(args.source), "show", f"{revision}:{path}"])


assert (args.source / pool.with_suffix(".S")).read_bytes().startswith(read(master, pool.with_suffix(".S")))
assert (args.source / pool.with_suffix(".h")).read_bytes() == read(master, pool.with_suffix(".h"))
approved_source = read(approved).decode()
gate = "!sliding_prefer_master(filter_wd, channels, tensor_bytes, input)"
assert approved_source.count(gate) == 1

simple_policy = """#if defined(CONFIG_ESP32S3_DATA_CACHE_SIZE) && CONFIG_ESP32S3_DATA_CACHE_SIZE < 0x10000
    if (filter == 3 && channels >= 64 && bytes >= 8192) {
        return true;
    }
    const unsigned min_channels = filter == 3 ? 32 : 64;
    const unsigned min_bytes = filter == 3 ? 16384 : 24576;
    return channels >= min_channels && bytes >= min_bytes &&
           (esp_ptr_external_ram(input) || esp_ptr_external_ram(output));
#else
"""
start = approved_source.index("    const bool ext = esp_ptr_external_ram(input);")
end = approved_source.index("\n}", start)
simple = (approved_source[:start] + simple_policy + approved_source[start:end] +
          "\n#endif" + approved_source[end:])
simple = simple.replace("#include <esp_memory_utils.h>", "#include <esp_memory_utils.h>\n#include <sdkconfig.h>")
simple = simple.replace("uint64_t bytes, const int8_t *input)", "uint64_t bytes, const int8_t *input,\n"
                        "                                         const int8_t *output)")
simple = simple.replace(gate, gate[:-1] + ", output)")

generalized_source = read(generalized).decode()
threshold = "!full_range && channels >= 32"
assert generalized_source.count(threshold) == 1
trial = generalized_source.replace(threshold, "channels >= (full_range ? 128 : 32)")

args.output.mkdir(parents=True, exist_ok=True)
for name, source in {
    "upstream": read(master).decode(),
    "approved": approved_source,
    "pixel": approved_source.replace(gate, "false"),
    "sliding": approved_source.replace(gate, "true"),
    "current": read(current).decode(),
    "simple": simple,
    "trial": trial,
}.items():
    entry_point = "void esp_nn_max_pool_s8_esp32s3("
    assert source.count(entry_point) == 1
    (args.output / f"{name}.c").write_text(source.replace(entry_point, f"void bench_{name}("))
