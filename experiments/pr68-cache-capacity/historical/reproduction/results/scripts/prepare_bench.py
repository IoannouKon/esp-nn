from pathlib import Path

root = Path(__file__).resolve().parents[2]
pool = Path("src/pooling/esp_nn_max_pool_s8_esp32s3.c")
main = root / "bench_policy/main"

def source(checkout, path):
    return (root / checkout / "esp-nn" / path).read_bytes()

assert source("proposed", pool.with_suffix(".S")).startswith(source("master", pool.with_suffix(".S")))
assert source("proposed", pool.with_suffix(".h")) == source("master", pool.with_suffix(".h"))
master = source("master", pool).decode()
approved = source("approved", pool).decode()
gate = "!sliding_prefer_master(filter_wd, channels, tensor_bytes, input)"
assert approved.count(gate) == 1

for name, text in {
    "upstream": master,
    "pixel": approved.replace(gate, "false"),
    "sliding": approved.replace(gate, "true"),
    "approved": approved,
}.items():
    signature = "void esp_nn_max_pool_s8_esp32s3("
    assert text.count(signature) == 1
    (main / f"{name}.c").write_text(text.replace(signature, f"void bench_{name}("))
