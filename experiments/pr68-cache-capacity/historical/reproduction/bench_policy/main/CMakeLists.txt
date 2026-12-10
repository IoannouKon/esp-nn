set(dispatchers upstream.c pixel.c sliding.c approved.c)
idf_component_register(SRCS "bench_policy.c" ${dispatchers}
    PRIV_INCLUDE_DIRS "../../proposed/esp-nn/src/pooling"
    PRIV_REQUIRES esp-nn esp_app_format esp_hw_support esp_driver_usb_serial_jtag esp_rom freertos soc)
set_source_files_properties(${dispatchers} PROPERTIES COMPILE_OPTIONS "-mlongcalls;-fno-unroll-loops;-O2;-Wno-unused-function;-Werror=vla")
