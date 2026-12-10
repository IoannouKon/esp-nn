#include <inttypes.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "driver/usb_serial_jtag.h"
#include "esp_app_desc.h"
#include "esp_cpu.h"
#include "esp_heap_caps.h"
#include "esp_memory_utils.h"
#include "esp_rom_sys.h"
#include "esp_system.h"
#include "esp32s3/rom/cache.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "soc/extmem_reg.h"
#include "soc/soc.h"
#include "sdkconfig.h"
#include "esp_nn.h"

typedef void pool_fn(const int8_t *, uint16_t, uint16_t, int8_t *, uint16_t,
                     uint16_t, uint16_t, uint16_t, uint16_t, uint16_t,
                     uint16_t, uint16_t, int32_t, int32_t, uint16_t);
extern pool_fn bench_upstream, bench_pixel, bench_sliding, bench_approved, bench_current, bench_simple, bench_trial;

typedef struct {
    const char *name;
    pool_fn *call;
} mode_timing_t;

static const mode_timing_t modes[] = {
#if defined(BENCH_FINAL_ONLY)
    {"base", bench_upstream}, {"a", bench_approved}, {"current", bench_current},
    {"simple", bench_simple}, {"candidate", esp_nn_max_pool_s8_esp32s3},
#else
    {"base", bench_upstream}, {"pixel", bench_pixel}, {"sliding", bench_sliding},
    {"a", bench_approved}, {"current", bench_current}, {"simple", bench_simple},
    {"candidate", esp_nn_max_pool_s8_esp32s3}, {"trial", bench_trial},
#endif
};

enum { GUARD = 64, MODES = sizeof(modes) / sizeof(*modes), MAX_ROUNDS = 5 };

static void send(const char *line)
{
    usb_serial_jtag_write_bytes(line, strlen(line), pdMS_TO_TICKS(1000));
}

static void environment(void)
{
    unsigned i_ctrl = REG_READ(EXTMEM_ICACHE_CTRL_REG);
    unsigned d_ctrl = REG_READ(EXTMEM_DCACHE_CTRL_REG);
    char msg[480];
    char hash[65];
    esp_app_get_elf_sha256(hash, sizeof(hash));
    const uint32_t internal = MALLOC_CAP_INTERNAL | MALLOC_CAP_8BIT;
    const uint32_t external = MALLOC_CAP_SPIRAM | MALLOC_CAP_8BIT;
    const unsigned physical_cache = (d_ctrl & EXTMEM_DCACHE_SIZE_MODE) ? 64u : 32u;
#if CONFIG_ESP32S3_DATA_CACHE_16KB
    const unsigned cache_profile = 16;
#else
    const unsigned cache_profile = physical_cache;
#endif
    snprintf(msg, sizeof(msg),
             "ENV,%s,%s,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u,%u\n",
             hash, esp_get_idf_version(), (unsigned)esp_rom_get_cpu_ticks_per_us(),
             (i_ctrl & EXTMEM_ICACHE_SIZE_MODE) ? 32u : 16u,
             (i_ctrl & EXTMEM_ICACHE_WAY_MODE) ? 8u : 4u,
             (unsigned)Cache_Get_ICache_Line_Size(),
             cache_profile,
             CONFIG_ESP32S3_DCACHE_ASSOCIATED_WAYS, (unsigned)Cache_Get_DCache_Line_Size(),
             CONFIG_SPIRAM_SPEED, (unsigned)heap_caps_get_total_size(internal),
             (unsigned)heap_caps_get_free_size(internal),
             (unsigned)heap_caps_get_largest_free_block(internal),
             (unsigned)heap_caps_get_total_size(external),
             (unsigned)heap_caps_get_free_size(external),
             (unsigned)heap_caps_get_largest_free_block(external), physical_cache, MODES);
    send(msg);
}

static bool placed(const int8_t *p, size_t size, bool external)
{
    if (!p || ((uintptr_t)p & 15u)) {
        return false;
    }
    const int8_t *last = p + size - 1;
    return external ? esp_ptr_external_ram(p) && esp_ptr_external_ram(last)
                    : esp_ptr_internal(p) && esp_ptr_internal(last);
}

static bool disjoint(const int8_t *a, const int8_t *b, size_t size)
{
    uintptr_t x = (uintptr_t)a, y = (uintptr_t)b;
    return (x < y ? y - x : x - y) >= size;
}

static void fill(int8_t *input, size_t bytes, uint32_t seed)
{
    for (size_t n = 0; n < bytes; n++) {
        seed ^= seed << 13;
        seed ^= seed >> 17;
        seed ^= seed << 5;
        input[n] = (int8_t)seed;
    }
}

static void call(pool_fn *fn, const int8_t *in, int8_t *out, unsigned h, unsigned w,
                 unsigned c, unsigned f, unsigned clamp)
{
    fn(in, w, h, out, w, h, 1, 1, f, f, f / 2, f / 2,
       clamp ? 0 : -128, clamp ? 96 : 127, c);
}

static void run(unsigned id, unsigned h, unsigned w, unsigned c, unsigned f,
                unsigned placement, unsigned clamp, unsigned rounds, bool inputs_first)
{
    char msg[240];
    if ((f != 3 && f != 5) || h < f || w < f || h > 1024 || w > 1024 ||
            c == 0 || c > 256 || c % 16 || placement > 3 || clamp > 1 || rounds == 0 || rounds > MAX_ROUNDS) {
        snprintf(msg, sizeof(msg), "FAIL,%u,unsupported\n", id);
        send(msg);
        return;
    }
    const size_t size = (size_t)h * w * c;
    const uint32_t internal = MALLOC_CAP_INTERNAL | MALLOC_CAP_8BIT;
    const uint32_t external = MALLOC_CAP_SPIRAM | MALLOC_CAP_8BIT;
    const bool input_external = (placement & 1u) != 0;
    const bool output_external = (placement & 2u) != 0;
    const uint32_t input_caps = input_external ? external : internal;
    const uint32_t output_caps = output_external ? external : internal;
    const unsigned n_inputs = input_external || output_external || size <= 49152 ? 2 : 1;
    const bool gold_external = input_external && output_external ? size > 102400 : size > 36864;
    const uint32_t gold_caps = gold_external ? external : internal;
    int8_t *input[2] = {0}, *gold[2] = {0};
    int8_t *raw = NULL;
    if (!inputs_first) {
        raw = heap_caps_aligned_alloc(16, size + 2 * GUARD, output_caps);
    }
    const char *failure = NULL;
    uint32_t cycles[MAX_ROUNDS][MODES];
    unsigned bad_round = 0, bad_mode = 0, bad_iter = 0;
    for (unsigned k = 0; k < n_inputs; k++) {
        input[k] = heap_caps_aligned_alloc(16, size, input_caps);
        gold[k] = heap_caps_aligned_alloc(16, size, gold_caps);
    }
    if (inputs_first) {
        raw = heap_caps_aligned_alloc(16, size + 2 * GUARD, output_caps);
    }
    int8_t *out = raw ? raw + GUARD : NULL;
    for (unsigned k = 0; k < n_inputs; k++) {
        if (!input[k] || !gold[k] || !raw) {
            failure = "allocation";
            goto done;
        }
        if (!placed(input[k], size, input_external) || !placed(raw, size + 2 * GUARD, output_external) ||
                !placed(gold[k], size, gold_external) || !disjoint(input[k], out, size)) {
            failure = "placement";
            goto done;
        }
        fill(input[k], size, 0xc0ffee42u ^ ((w * 257u + h) * 257u + c) ^ (k * 0x277b38a5u));
        call(esp_nn_max_pool_s8_ansi, input[k], gold[k], h, w, c, f, clamp);
    }

    for (unsigned r = 0; r < rounds; r++) {
        for (unsigned j = 0; j < MODES; j++) {
            unsigned m = (j + r + id) % MODES;
            uint32_t best = UINT32_MAX;
            for (unsigned it = 0; it < 9; it++) {
                unsigned k = it % n_inputs;
                memset(out, 0x5a ^ it, size);
                memset(raw, 0x36, GUARD);
                memset(out + size, 0xca, GUARD);
                portDISABLE_INTERRUPTS();
                uint32_t start = esp_cpu_get_cycle_count();
                call(modes[m].call, input[k], out, h, w, c, f, clamp);
                uint32_t elapsed = esp_cpu_get_cycle_count() - start;
                portENABLE_INTERRUPTS();
                if (it && elapsed < best) {
                    best = elapsed;
                }
                bool guard_ok = true;
                for (size_t i = 0; i < GUARD; i++) {
                    guard_ok &= (uint8_t)raw[i] == 0x36 && (uint8_t)out[size + i] == 0xca;
                }
                if (!guard_ok || memcmp(out, gold[k], size)) {
                    failure = guard_ok ? "mismatch" : "guard";
                    bad_round = r;
                    bad_mode = m;
                    bad_iter = it;
                    goto done;
                }
            }
            cycles[r][m] = best;
        }
        vTaskDelay(1);
    }

done:
    if (failure) {
        snprintf(msg, sizeof(msg), "FAIL,%u,%s,%s,%u,%u,%u,%u\n", id, failure,
                 modes[bad_mode].name, bad_round + 1, bad_iter, (unsigned)size,
                 (unsigned)heap_caps_get_largest_free_block(input_caps));
        send(msg);
    } else {
        for (unsigned r = 0; r < rounds; r++) {
            for (unsigned m = 0; m < MODES; m++) {
                snprintf(msg, sizeof(msg), "RUN,%u,%u,%s,%" PRIu32 ",%u,%u,%u,%08" PRIxPTR ",%08" PRIxPTR ",%08" PRIxPTR "\n",
                         id, r + 1, modes[m].name, cycles[r][m], (unsigned)size, n_inputs,
                         gold_external, (uintptr_t)input[0], (uintptr_t)input[1], (uintptr_t)out);
                send(msg);
            }
        }
        snprintf(msg, sizeof(msg), "DONE,%u,%u,%u\n", id, rounds, MODES);
        send(msg);
    }
    for (unsigned k = 0; k < n_inputs; k++) {
        heap_caps_free(input[k]);
        heap_caps_free(gold[k]);
    }
    heap_caps_free(raw);
}

void app_main(void)
{
    usb_serial_jtag_driver_config_t config = {
        .tx_buffer_size = 4096,
        .rx_buffer_size = 256,
    };
    ESP_ERROR_CHECK(usb_serial_jtag_driver_install(&config));
    char line[144];
    unsigned used = 0;
    for (;;) {
        char byte;
        if (usb_serial_jtag_read_bytes(&byte, 1, portMAX_DELAY) != 1) {
            continue;
        }
        if (byte == '\r') {
            continue;
        }
        if (byte != '\n' && used < sizeof(line) - 1) {
            line[used++] = byte;
            continue;
        }
        line[used] = 0;
        used = 0;
        if (strcmp(line, "ENV") == 0) {
            environment();
            continue;
        }
        unsigned id, h, w, c, f, placement, clamp, rounds, inputs_first;
        if (sscanf(line, "%u %u %u %u %u %u %u %u %u",
                   &id, &h, &w, &c, &f, &placement, &clamp, &rounds, &inputs_first) == 9) {
            run(id, h, w, c, f, placement, clamp, rounds, inputs_first != 0);
        }
    }
}
